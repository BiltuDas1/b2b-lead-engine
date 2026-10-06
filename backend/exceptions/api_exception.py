from fastapi import FastAPI, Request
from utils.status import Response


class APIException(Exception):
  def __init__(
    self,
    status_code: int,
    message: str,
  ):
    self.status_code = status_code
    self.message = message


def setAPIException(app: FastAPI):
  @app.exception_handler(APIException)
  async def api_exception_handler(
    request: Request,
    exc: APIException,
  ):
    return Response(status=False, message=exc.message).status(exc.status_code)
