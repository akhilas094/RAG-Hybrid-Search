
from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from backend.app.database.connection import get_db
from backend.app.models.user import User
from backend.app.models.document import Document

from backend.app.services.document_service import (
    save_document,
    UPLOAD_DIR
)


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload", status_code=201)
async def upload_document(
    file: UploadFile = File(...),
    user_id: int = Form(...),
    db: Session = Depends(get_db)
):

    result = None

    try:
        user = db.get(User, user_id)

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        result = await save_document(file)

        document = Document(
            user_id=user_id,
            filename=result["filename"],
            file_type=result["file_type"],
            file_path=result["file_path"],
            file_size=result["file_size"],
            status="uploaded"
        )

        db.add(document)
        db.flush()

        document_id = document.id

        db.commit()

        return {
            "message": "Document uploaded successfully",
            "document": {
                "id": document_id,
                "user_id": user_id,
                **result
            }
        }

    except SQLAlchemyError:
        db.rollback()

        if result is not None:
            saved_file = (
                UPLOAD_DIR / result["stored_filename"]
            )
            saved_file.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Failed to save document metadata"
        )

    finally:
        await file.close()
