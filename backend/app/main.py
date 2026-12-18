from sqlalchemy import text
from fastapi import HTTPException
from backend.app.database.connection import engine
from fastapi import FastAPI
from backend.app.api.documents import router as document_router

app = FastAPI(
    title="RAG Hybrid Search API",
    description="RAG Pipeline with Hybrid Search Over Internal Documents",
    version="1.0.0"
)
app.include_router(document_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to RAG Hybrid Search API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
@app.get("/db-test")
def test_database():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "success",
            "message": "PostgreSQL connected successfully"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )