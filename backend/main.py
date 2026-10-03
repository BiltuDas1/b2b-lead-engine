from fastapi import FastAPI
from core import lifespan
from routers import api_router
from exceptions import validation
import db
from core import settings

app = FastAPI(lifespan=lifespan.APILifeCycle)
app.include_router(api_router)

# Custom Exception
validation.setValidationException(app)

# Initialize Database
db.InitializeORM(app, settings.MYSQL_CONN_URI)
