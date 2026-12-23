
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    DateTime,
    UniqueConstraint,
    text
)

from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from backend.app.database.base import Base


class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    __table_args__ = (
        UniqueConstraint(
            "document_id",
            "chunking_strategy",
            "chunk_index",
            name="uq_document_chunk"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    document_id = Column(
        Integer,
        ForeignKey("documents.id"),
        nullable=False,
        index=True
    )

    chunk_index = Column(Integer, nullable=False)

    content = Column(Text, nullable=False)

    chunking_strategy = Column(
        String(30),
        nullable=False
    )

    page_number = Column(Integer, nullable=True)

    token_count = Column(Integer, nullable=True)

    content_hash = Column(
        String(64),
        nullable=True,
        index=True
    )

    embedding_id = Column(
        String(255),
        unique=True,
        nullable=True
    )

    sources = Column(
        JSONB,
        nullable=False,
        default=list,
        server_default=text("'[]'::jsonb")
    )

    near_duplicate_sources = Column(
        JSONB,
        nullable=False,
        default=list,
        server_default=text("'[]'::jsonb")
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
