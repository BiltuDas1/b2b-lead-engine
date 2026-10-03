from fastapi import APIRouter
from schemas import validation_error
from . import users, upload, jobs

api_router = APIRouter(
  prefix="/api/v1",
  responses={
    422: {
      "model": validation_error.ValidationErrorResponse,
      "description": "Validation Error",
      "content": {
        "application/json": {
          "example": {
            "success": False,
            "message": "Validation failed",
            "errors": [{"field": "totp", "message": "totp can only be numbers"}],
          }
        }
      },
    }
  },
)

api_router.include_router(users.router)
api_router.include_router(upload.router)
api_router.include_router(jobs.router)
