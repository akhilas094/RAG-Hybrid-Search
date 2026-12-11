
from fastapi import FastAPI

app = FastAPI(
    title="RAG Hybrid Search API",
    description="RAG Pipeline with Hybrid Search Over Internal Documents",
    version="1.0.0"
)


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
