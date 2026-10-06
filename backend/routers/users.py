from fastapi import APIRouter
from utils.status import Response
from fastapi import status
from schemas.login import LoginSchema
from services.login import login_user
from utils import auth_cookie

router = APIRouter(prefix="/auth")


@router.post("/login", summary="Login User")
async def login(request: LoginSchema):
  """
  Endpoint to perform login operation
  """
  token = await login_user(request.totp)
  if token is None:
    return Response(status=False, message="invalid code").status(
      status.HTTP_400_BAD_REQUEST
    )

  return auth_cookie.setAuthCookies(
    Response(status=True, message="login successful").status(status.HTTP_200_OK), token
  )
