
from sqlalchemy import (
    Column,
    Integer,
    Text,
    Float,
    Boolean,
    ForeignKey,
    DateTime,
    CheckConstraint,
    UniqueConstraint
)
from sqlalchemy.sql import func
from backend.app.database.base import Base


class Citation(Base):
    __tablename__ = "citations"

    __table_args__ = (
        CheckConstraint(
            "verification_score >= 0 AND verification_score <= 1",
            name="ck_citation_verification"
        ),
        UniqueConstraint(
            "answer_id",
            "citation_number",
            name="uq_answer_citation"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    answer_id = Column(
        Integer,
        ForeignKey("answers.id"),
        nullable=False,
        index=True
    )

    chunk_id = Column(
        Integer,
        ForeignKey("document_chunks.id"),
        nullable=False,
        index=True
    )

    citation_number = Column(Integer, nullable=False)

    cited_text = Column(Text, nullable=False)

    is_verified = Column(Boolean, nullable=True)

    verification_score = Column(Float, nullable=True)

    verification_reason = Column(Text, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
