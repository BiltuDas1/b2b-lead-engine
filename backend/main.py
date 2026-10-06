from fastapi import FastAPI
from core import lifespan
from routers import api_router
from exceptions import validation, api_exception
import db
from core import settings, debug
from scalar_fastapi import add_scalar_reference


app = FastAPI(
  title="B2B Engine API", docs_url=None, redoc_url=None, lifespan=lifespan.APILifeCycle
)
if debug.DEBUG:
  add_scalar_reference(app, route="/docs")
app.include_router(api_router)

# Custom Exception
validation.setValidationException(app)
api_exception.setAPIException(app)

# Initialize Database
db.InitializeORM(app, settings.MYSQL_CONN_URI)
