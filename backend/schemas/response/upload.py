from pydantic import BaseModel

class UploadFileData(BaseModel):
  filename: str

class UploadFile(BaseModel):
  status: bool
  message: str = "upload successful"
  data: UploadFileData
