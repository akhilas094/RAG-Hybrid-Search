
from sqlalchemy import (
    Column,
    Integer,
    String,
    BigInteger,
    ForeignKey,
    DateTime
)
from sqlalchemy.sql import func
from backend.app.database.base import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    filename = Column(String(255), nullable=False)

    file_type = Column(String(20), nullable=False)

    file_path = Column(String(500), nullable=False)

    file_size = Column(BigInteger, nullable=False)

    status = Column(
        String(30),
        nullable=False,
        default="pending"
    )

    uploaded_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
