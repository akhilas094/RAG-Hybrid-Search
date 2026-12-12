
from backend.app.database.connection import engine
from backend.app.database.base import Base
import backend.app.models


def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    init_db()
