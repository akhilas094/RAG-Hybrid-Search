
from typing import Literal

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Depends,
    HTTPException,
    Query
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from pypdf.errors import PdfReadError

from backend.app.database.connection import get_db
from backend.app.models.user import User
from backend.app.models.document import Document

from backend.app.services.text_extractor import extract_text
from backend.app.services.text_preprocessor import preprocess_pages

from backend.app.services.chunk_storage_service import (
    store_document_chunks
)

from backend.app.services.deduplication_service import (
    remove_exact_duplicates,
    remove_near_duplicates
)

from backend.app.services.chunking_service import (
    fixed_size_chunking,
    structure_aware_chunking,
    semantic_chunking,
    DEFAULT_CHUNK_SIZE,
    DEFAULT_CHUNK_OVERLAP
)

from backend.app.services.document_service import (
    BASE_DIR,
    save_document,
    UPLOAD_DIR
)


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


# Document Upload API

@router.post("/upload", status_code=201)
async def upload_document(
    file: UploadFile = File(...),
    user_id: int = Form(...),
    db: Session = Depends(get_db)
):

    result = None

    try:
        user = db.get(User, user_id)

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        result = await save_document(file)

        document = Document(
            user_id=user_id,
            filename=result["filename"],
            file_type=result["file_type"],
            file_path=result["file_path"],
            file_size=result["file_size"],
            status="uploaded"
        )

        db.add(document)
        db.flush()

        document_id = document.id

        db.commit()

        return {
            "message": "Document uploaded successfully",
            "document": {
                "id": document_id,
                "user_id": user_id,
                **result
            }
        }

    except SQLAlchemyError:
        db.rollback()

        if result is not None:
            saved_file = (
                UPLOAD_DIR / result["stored_filename"]
            )
            saved_file.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Failed to save document metadata"
        )

    finally:
        await file.close()


# Text Extraction and Preprocessing API

@router.post("/{document_id}/extract")
def extract_document(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = db.get(Document, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    file_path = (BASE_DIR / document.file_path).resolve()

    if not file_path.is_relative_to(UPLOAD_DIR.resolve()):
        raise HTTPException(
            status_code=400,
            detail="Invalid document path"
        )

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Document file not found"
        )

    try:
        raw_pages = extract_text(file_path)

        pages = preprocess_pages(raw_pages)

        total_characters = sum(
            len(page["text"]) for page in pages
        )

        if document.status != "stored":
            document.status = "preprocessed"

        db.commit()

        return {
            "message": "Text extracted and preprocessed successfully",
            "document_id": document_id,
            "filename": document.filename,
            "file_type": document.file_type,
            "status": document.status,
            "total_sections": len(pages),
            "total_characters": total_characters,
            "content": pages
        }

    except (ValueError, UnicodeError, PdfReadError):
        db.rollback()

        raise HTTPException(
            status_code=422,
            detail="Unable to extract readable text"
        )

    except (SQLAlchemyError, OSError):
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Document extraction failed"
        )


# Document Chunking, Deduplication and Storage API

@router.post("/{document_id}/chunk")
def chunk_document(
    document_id: int,

    chunking_strategy: Literal[
        "fixed_size",
        "structure_aware",
        "semantic"
    ] = Query("fixed_size"),

    chunk_size: int = Query(
        DEFAULT_CHUNK_SIZE,
        ge=1,
        le=10000
    ),

    chunk_overlap: int = Query(
        DEFAULT_CHUNK_OVERLAP,
        ge=0
    ),

    similarity_threshold: float = Query(
        0.5,
        ge=0,
        le=1
    ),

    deduplication: Literal[
        "none",
        "exact",
        "near"
    ] = Query("exact"),

    duplicate_threshold: float = Query(
        0.95,
        ge=0,
        le=1
    ),

    db: Session = Depends(get_db)
):

    if chunking_strategy == "fixed_size":

        if chunk_overlap >= chunk_size:

            raise HTTPException(
                status_code=400,
                detail="Chunk overlap must be smaller than chunk size"
            )

    document = db.get(Document, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    file_path = (
        BASE_DIR / document.file_path
    ).resolve()

    if not file_path.is_relative_to(UPLOAD_DIR.resolve()):
        raise HTTPException(
            status_code=400,
            detail="Invalid document path"
        )

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Document file not found"
        )

    try:

        # Text Extraction and Preprocessing

        raw_pages = extract_text(file_path)

        pages = preprocess_pages(raw_pages)

        effective_overlap = 0
        effective_threshold = None

        # Fixed-size Chunking

        if chunking_strategy == "fixed_size":

            chunks = fixed_size_chunking(
                pages,
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap
            )

            effective_overlap = chunk_overlap

        # Structure-aware Chunking

        elif chunking_strategy == "structure_aware":

            chunks = structure_aware_chunking(
                pages,
                chunk_size=chunk_size
            )

        # Semantic Chunking

        else:

            chunks = semantic_chunking(
                pages,
                chunk_size=chunk_size,
                similarity_threshold=similarity_threshold
            )

            effective_threshold = similarity_threshold

        # Duplicate Detection

        original_count = len(chunks)

        exact_removed = 0
        near_removed = 0

        # Exact Duplicate Detection

        if deduplication == "exact":

            result = remove_exact_duplicates(chunks)

            chunks = result["chunks"]

            exact_removed = result["duplicates_removed"]

        # Near-duplicate Detection

        elif deduplication == "near":

            result = remove_near_duplicates(
                chunks,
                similarity_threshold=duplicate_threshold
            )

            chunks = result["chunks"]

            exact_removed = result[
                "exact_duplicates_removed"
            ]

            near_removed = result[
                "near_duplicates_removed"
            ]

        # Store Chunks in PostgreSQL

        storage_result = store_document_chunks(
            db=db,
            document_id=document_id,
            chunks=chunks,
            chunking_strategy=chunking_strategy
        )

        # Update Document Status

        document.status = "stored"

        db.commit()

        # API Response

        return {
            "message": "Document processed and stored successfully",
            "document_id": document_id,
            "filename": document.filename,
            "status": document.status,
            "chunking_strategy": chunking_strategy,
            "chunk_size": chunk_size,
            "chunk_overlap": effective_overlap,
            "similarity_threshold": effective_threshold,
            "deduplication": deduplication,
            "duplicate_threshold": (
                duplicate_threshold
                if deduplication == "near"
                else None
            ),
            "original_count": original_count,
            "unique_count": (
                len(chunks)
                if deduplication != "none"
                else None
            ),
            "exact_duplicates_removed": exact_removed,
            "near_duplicates_removed": near_removed,
            "duplicates_removed": (
                original_count - len(chunks)
            ),
            "total_chunks": len(chunks),
            "stored_count": storage_result["stored_count"],
            "replaced_count": storage_result["replaced_count"],
            "chunk_ids": storage_result["chunk_ids"],
            "chunks": chunks
        }

    except (ValueError, UnicodeError, PdfReadError):
        db.rollback()

        raise HTTPException(
            status_code=422,
            detail="Unable to process or store document chunks"
        )

    except (SQLAlchemyError, OSError, RuntimeError):
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Document processing failed"
        )
