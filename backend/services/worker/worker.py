from core.cache import is_stale
from models import Leads
from utils import email, ai
from core import settings


async def worker():
  global is_stale
  EMAIL = email.Email(settings.RESEND_API_KEY)
  AI = ai.AI(settings.MODEL_API_KEY)

  while True:
    await is_stale.wait()
    is_stale.clear()

    leads = await Leads.without_email_records()
    for lead in leads:
      await EMAIL.send_email(
        to=[lead.email], from_email=settings.RESEND_SENDER_EMAIL, subject="", body=""
      )
