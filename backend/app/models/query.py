
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func
from backend.app.database.base import Base


class Query(Base):
    __tablename__ = "queries"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    question = Column(Text, nullable=False)

    retrieval_method = Column(
        String(30),
        nullable=False,
        default="hybrid"
    )

    chunking_strategy = Column(
        String(30),
        nullable=False,
        default="fixed_size"
    )

    top_k = Column(
        Integer,
        nullable=False,
        default=5
    )

    status = Column(
        String(30),
        nullable=False,
        default="pending"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
