from fastapi import FastAPI
from contextlib import asynccontextmanager


@asynccontextmanager
async def APILifeCycle(app: FastAPI):
  yield
