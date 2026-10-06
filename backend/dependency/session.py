from fastapi import Header, Request
from typing import Annotated
from utils.jwt import access_token
from utils.status import HTTPStatus
from exceptions.api_exception import APIException


async def verify_session(
  request: Request, authorization: Annotated[str | None, Header()] = None
):
  if not authorization:
    raise APIException(
      status_code=HTTPStatus.HTTP_401_UNAUTHORIZED,
      message="no authorization header found",
    )
  try:
    request.state.jwt = access_token.AccessToken.from_token(authorization)
  except Exception:
    raise APIException(
      status_code=HTTPStatus.HTTP_401_UNAUTHORIZED,
      message="invalid or expired jwt token",
    )
