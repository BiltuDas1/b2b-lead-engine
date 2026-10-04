import pandas
from pathlib import Path
from core import settings, cache
from models import Leads, LeadRecords, LeadRecordStatus
from typing import Any, cast
from tortoise.transactions import in_transaction
import os


async def process_csv(filename: str):
  extension = Path(filename).suffix
  file_path = settings.UPLOAD_DIR / filename

  if not Path(file_path).exists():
    raise FileNotFoundError(f"File doesn't exist: {filename}")

  df = pandas.DataFrame()
  if extension == ".csv":
    df = pandas.read_csv(file_path)
  elif extension == ".xls" or extension == ".xlsx":
    df = pandas.read_excel(file_path)
  else:
    raise ValueError(f"Invalid extension {extension}")

  rows = cast(list[dict[str, Any]], df.to_dict(orient="records"))
  leads = [Leads(**row) for row in rows]

  record = await LeadRecords.create(filename=filename)
  try:
    async with in_transaction():
      await Leads.bulk_create(leads, batch_size=1000, ignore_conflicts=True)
  except Exception as e:
    record.status = LeadRecordStatus.FAILED
    await record.save()
    raise e

  record.status = LeadRecordStatus.SUCCESS
  await record.save()

  os.remove(file_path)
  cache.is_stale.set()
