from fastapi import APIRouter
from utils.status import Response
from fastapi import status
from schemas.login import LoginSchema


router = APIRouter(prefix="/auth", tags=["Users"])


@router.post("/login")
async def login(request: LoginSchema):
  """
  Endpoint to perform login operation
  """
  return Response(status=True, message=request.totp).status(status.HTTP_200_OK)
