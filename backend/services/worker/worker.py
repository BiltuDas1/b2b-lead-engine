from core.cache import is_stale
from models import Leads


async def worker():
  global is_stale

  while True:
    await is_stale.wait()
    is_stale.clear()

    leads = await Leads.without_email_records()
