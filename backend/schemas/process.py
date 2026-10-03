from pydantic import BaseModel, Field


class ProcessCSVSchema(BaseModel):
  filename: str = Field(...)
