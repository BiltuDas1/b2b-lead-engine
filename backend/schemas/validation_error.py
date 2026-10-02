from pydantic import BaseModel


class ValidationErrorResponse(BaseModel):
  status: bool
  message: str
  errors: dict[str, str]
