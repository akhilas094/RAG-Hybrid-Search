
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Float,
    ForeignKey,
    DateTime,
    CheckConstraint
)
from sqlalchemy.sql import func
from backend.app.database.base import Base


class EvaluationResult(Base):
    __tablename__ = "evaluation_results"

    __table_args__ = (
        CheckConstraint(
            "correctness >= 0 AND correctness <= 1",
            name="ck_eval_correctness"
        ),
        CheckConstraint(
            "faithfulness >= 0 AND faithfulness <= 1",
            name="ck_eval_faithfulness"
        ),
        CheckConstraint(
            "retrieval_relevance >= 0 AND retrieval_relevance <= 1",
            name="ck_eval_relevance"
        ),
        CheckConstraint(
            "citation_accuracy >= 0 AND citation_accuracy <= 1",
            name="ck_eval_citation"
        ),
        CheckConstraint(
            "overall_score >= 0 AND overall_score <= 1",
            name="ck_eval_overall"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    answer_id = Column(
        Integer,
        ForeignKey("answers.id"),
        nullable=False,
        index=True
    )

    expected_answer = Column(Text, nullable=True)

    correctness = Column(Float, nullable=True)

    faithfulness = Column(Float, nullable=True)

    retrieval_relevance = Column(Float, nullable=True)

    citation_accuracy = Column(Float, nullable=True)

    overall_score = Column(Float, nullable=True)

    evaluator = Column(String(100), nullable=True)

    remarks = Column(Text, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
