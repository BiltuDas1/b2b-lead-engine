import jwt
import time
from core import settings
from dataclasses import dataclass, asdict


@dataclass(frozen=True)
class AccessTokenPayload:
  sub: str
  iat: int
  exp: int
  type: str = "access"


class AccessToken:
  def __init__(self, sub: str):
    now = int(time.time())
    self.__payload = AccessTokenPayload(
      sub=sub,
      iat=now,
      exp=now + settings.ACCESS_TOKEN_EXPIRY,
    )

    self.__token = jwt.encode(
      payload=asdict(self.__payload),
      key=settings.EDDSA_KEY.private_key(),
      algorithm="EdDSA",
    )

  def get_token(self) -> str:
    return self.__token

  def get_sub(self) -> str:
    return self.__payload.sub

  def creation_time(self) -> int:
    return self.__payload.iat

  def expiry_time(self) -> int:
    return self.__payload.exp

  @classmethod
  def from_token(cls, token: str) -> AccessToken:
    obj = cls.__new__(cls)
    obj.__payload = AccessTokenPayload(
      **jwt.decode(
        token,
        key=settings.EDDSA_KEY.public_key(),
        algorithms=["EdDSA"],
        verify=True,
      )
    )
    obj.__token = token
    return obj
