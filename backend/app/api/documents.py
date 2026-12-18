
from fastapi import APIRouter, UploadFile, File

from backend.app.services.document_service import (
    save_document
)


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload", status_code=201)
async def upload_document(
    file: UploadFile = File(...)
):

    try:
        result = await save_document(file)

        return {
            "message": "Document uploaded successfully",
            "document": result
        }

    finally:
        await file.close()
