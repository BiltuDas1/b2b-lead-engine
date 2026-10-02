from pydantic import BaseModel, Field, field_validator


class LoginSchema(BaseModel):
  totp: str = Field(..., max_length=6)

  @field_validator("totp")
  def totp_validator(cls, totp: str):
    if not totp.isnumeric():
      raise ValueError("totp can only be numbers")
    return totp
