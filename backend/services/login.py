import pyotp
from core import settings
from utils.jwt import access_token


async def login_user(code: str) -> access_token.AccessToken | None:
  totp = pyotp.TOTP(settings.TOTP_SECRET_KEY)
  if not totp.verify(code):
    return None

  return access_token.AccessToken("admin")
