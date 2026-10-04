from fastapi import FastAPI
from contextlib import asynccontextmanager
from services.worker import worker
import asyncio


@asynccontextmanager
async def APILifeCycle(app: FastAPI):
  bg_task = asyncio.create_task(worker.worker())

  yield

  bg_task.cancel()
