
from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from pypdf.errors import PdfReadError

from backend.app.database.connection import get_db
from backend.app.models.user import User
from backend.app.models.document import Document

from backend.app.services.text_extractor import extract_text
from backend.app.services.text_preprocessor import preprocess_pages

from backend.app.services.document_service import (
    BASE_DIR,
    save_document,
    UPLOAD_DIR
)


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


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

        document.status = "preprocessed"

        db.commit()

        return {
            "message": "Text extracted and preprocessed successfully",
            "document_id": document_id,
            "filename": document.filename,
            "file_type": document.file_type,
            "status": "preprocessed",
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
