from pathlib import Path
from datetime import datetime
from fastapi import APIRouter, UploadFile, File, Depends
import shutil
import re
from core import settings
from utils.status import Response, HTTPStatus
from dependency import session
from schemas.response import upload


router = APIRouter(
  prefix="/upload", dependencies=[Depends(session.verify_session)]
)
MAX_FILENAME_LENGTH = 50


@router.post("/file", response_model=upload.UploadFile, status_code=HTTPStatus.HTTP_201_CREATED)
async def upload_file(file: UploadFile = File(...)):
  filename = file.filename

  if filename is None:
    raise ValueError("Filename is required")

  original_name = Path(filename).stem
  extension = Path(filename).suffix

  # Remove unsafe characters
  safe_name = re.sub(r"[^a-zA-Z0-9_-]", "_", original_name)

  # Trim long filenames
  safe_name = safe_name[:MAX_FILENAME_LENGTH]

  timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

  filename = f"{safe_name}_{timestamp}{extension}"
  file_path = settings.UPLOAD_DIR / filename

  with open(file_path, "wb") as buffer:
    shutil.copyfileobj(file.file, buffer)

  return Response(
    status=True,
    message="upload successful",
    data={
      "filename": filename,
    },
  ).status(HTTPStatus.HTTP_201_CREATED)
