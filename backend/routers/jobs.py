from fastapi import APIRouter, Depends
from schemas.process import ProcessCSVSchema
from services import process
from utils.status import Response, HTTPStatus
from dependency import session


router = APIRouter(
  prefix="/jobs", tags=["Jobs"], dependencies=[Depends(session.verify_session)]
)


@router.post("/process-csv")
async def process_csv(request: ProcessCSVSchema):
  try:
    await process.process_csv(request.filename)
    return Response(status=True, message="task complete").status(HTTPStatus.HTTP_200_OK)
  except FileNotFoundError:
    return Response(status=False, message="file not found").status(
      HTTPStatus.HTTP_404_NOT_FOUND
    )
  except ValueError as e:
    return Response(status=False, message=str(e).lower()).status(
      HTTPStatus.HTTP_400_BAD_REQUEST
    )
  except Exception:
    return Response(status=False, message="unknown error occured").status(
      HTTPStatus.HTTP_500_INTERNAL_SERVER_ERROR
    )
