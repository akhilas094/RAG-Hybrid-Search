
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Float,
    Boolean,
    ForeignKey,
    DateTime,
    CheckConstraint
)
from sqlalchemy.sql import func
from backend.app.database.base import Base


class Answer(Base):
    __tablename__ = "answers"

    __table_args__ = (
        CheckConstraint(
            "confidence_score >= 0 AND confidence_score <= 1",
            name="ck_answer_confidence"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    query_id = Column(
        Integer,
        ForeignKey("queries.id"),
        nullable=False,
        index=True
    )

    answer_text = Column(Text, nullable=False)

    confidence_score = Column(Float, nullable=True)

    llm_model = Column(String(100), nullable=True)

    response_time = Column(Float, nullable=True)

    is_abstained = Column(
        Boolean,
        nullable=False,
        default=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
