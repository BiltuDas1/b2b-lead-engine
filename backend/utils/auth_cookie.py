from utils.status import Response, HTTPStatus
from fastapi.responses import Response as ResponseEmpty
from utils.jwt import access_token
from datetime import datetime, timezone
from core import debug


def setAuthCookies(response: Response, jwt: access_token.AccessToken) -> Response:
  """
  Stores the JWT Cookie in a Response and return a Response object of it

  :param response: The response object to modify
  :type response: Response
  :param jwt: The JWT Token to store
  :type jwt: access_token.AccessToken
  :return: Response object with the JWT Token
  :rtype: Response
  """
  response.add_cookie(
    key="jwt",
    value=jwt.get_token(),
    expires=datetime.fromtimestamp(timestamp=jwt.expiry_time(), tz=timezone.utc),
    secure=not debug.DEBUG,
    httponly=True,
    samesite="lax",
    path="/",
  )

  return response


def deleteAuthCookies() -> ResponseEmpty:
  """
  Returns response of deleting the JWT Cookie
  """
  response = ResponseEmpty(status_code=HTTPStatus.HTTP_204_NO_CONTENT)
  response.delete_cookie(key="jwt", path="/")
  return response
