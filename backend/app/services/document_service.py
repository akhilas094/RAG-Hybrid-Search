
from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile, HTTPException


BASE_DIR = Path(__file__).resolve().parents[3]

UPLOAD_DIR = BASE_DIR / "uploads"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".txt",
    ".md",
    ".html"
}

MAX_FILE_SIZE = 10 * 1024 * 1024


async def save_document(file: UploadFile):

    filename = file.filename or ""

    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format"
        )

    content = await file.read(MAX_FILE_SIZE + 1)

    file_size = len(content)

    if file_size == 0:
        raise HTTPException(
            status_code=400,
            detail="Empty files are not allowed"
        )

    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds 10 MB"
        )

    unique_filename = f"{uuid4().hex}{extension}"

    file_path = UPLOAD_DIR / unique_filename

    file_path.write_bytes(content)

    return {
        "filename": filename,
        "stored_filename": unique_filename,
        "file_path": f"uploads/{unique_filename}",
        "file_type": extension.lstrip("."),
        "file_size": file_size,
        "status": "uploaded"
    }
