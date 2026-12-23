
from sqlalchemy.orm import Session

from backend.app.models.chunk import DocumentChunk
from backend.app.models.document import Document

from backend.app.services.deduplication_service import (
    generate_content_hash
)


def store_document_chunks(
    db: Session,
    document_id: int,
    chunks: list,
    chunking_strategy: str
):

    if not chunks:
        raise ValueError("No chunks available to store")

    # Lock document during storage

    document = (
        db.query(Document)
        .filter(Document.id == document_id)
        .with_for_update()
        .first()
    )

    if document is None:
        raise ValueError("Document not found")

    # Check existing chunks for this strategy

    existing_chunks = (
        db.query(DocumentChunk)
        .filter(
            DocumentChunk.document_id == document_id,
            DocumentChunk.chunking_strategy == chunking_strategy
        )
        .all()
    )

    # Protect chunks already indexed in vector storage

    if any(chunk.embedding_id for chunk in existing_chunks):
        raise ValueError(
            "Indexed chunks cannot be replaced directly"
        )

    # Remove previous chunks for the same strategy

    for existing_chunk in existing_chunks:
        db.delete(existing_chunk)

    db.flush()

    stored_chunks = []

    # Store new chunks

    for index, chunk in enumerate(chunks):

        content = chunk["content"]

        content_hash = chunk.get(
            "content_hash"
        ) or generate_content_hash(content)

        sources = chunk.get("sources") or [
            {
                "original_chunk_index": chunk["chunk_index"],
                "page_number": chunk.get("page_number")
            }
        ]

        document_chunk = DocumentChunk(
            document_id=document_id,
            chunk_index=index,
            content=content,
            chunking_strategy=chunking_strategy,
            page_number=chunk.get("page_number"),
            token_count=None,
            content_hash=content_hash,
            embedding_id=None,
            sources=sources,
            near_duplicate_sources=chunk.get(
                "near_duplicate_sources", []
            )
        )

        db.add(document_chunk)

        stored_chunks.append(document_chunk)

    db.flush()

    return {
        "document_id": document_id,
        "chunking_strategy": chunking_strategy,
        "stored_count": len(stored_chunks),
        "replaced_count": len(existing_chunks),
        "chunk_ids": [
            chunk.id for chunk in stored_chunks
        ]
    }
