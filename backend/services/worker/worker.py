from core.cache import is_stale
from models import Leads, EmailLeads
from utils import email, openai
from core import settings
from tortoise.transactions import in_transaction
import asyncio
from datetime import datetime, UTC
import json

SYSTEM_PROMPT = """
You are a professional B2B cold email copywriter working for Geniva Intelligence.

Your task is to write a personalized cold outreach email using the lead and company information provided by the user.

Requirements:
- Write in a natural and human tone.
- Keep the email concise and easy to read.
- The email body must be under 100 words.
- Do not use em dashes (—).
- Do not use excessive sales language, hype, buzzwords, or marketing clichés.
- Do not invent facts that are not present in the provided data.
- If information is missing, write a generic but professional email using only the available details.
- Focus on relevance and personalization when possible.
- The subject should ideally be under 30 characters. If that is not possible, keep it between 30 and 70 characters.
- Do not include the recipient's email address in the output.
- Do not include placeholders such as [Name], [Company], or similar unless the corresponding value is missing.
- Do not use markdown.

You work for Geniva Intelligence, a company that provides:
- AI Automation
- AI Agents
- Machine Learning Solutions
- Custom Software Development
- Business Process Automation

Return a valid JSON object only.

Schema:

{
  "subject": "string",
  "body": "string"
}

Rules for JSON:
- Return only JSON.
- No explanations.
- No markdown.
- No code fences.
- No additional keys.
- The response must be valid JSON that can be parsed directly.

Example Output:

{
  "subject": "Quick Question",
  "body": "Hi John,\n\nI came across ABC Logistics and noticed your work in the logistics space. We help companies streamline operations through AI automation and custom software solutions.\n\nWould you be open to a brief conversation to see if there may be opportunities to improve efficiency within your workflows?\n\nBest regards,\nGeniva Intelligence"
}

The user will provide the company and contact information in the next message.
"""


async def worker():
  global is_stale
  EMAIL = email.Email(settings.RESEND_API_KEY)
  OPENAI = openai.AI(settings.OPENAI_API_KEY, settings.OPENAI_BASE_URL)
  OPENAI.update_system_prompt(SYSTEM_PROMPT)

  while True:
    await is_stale.wait()
    is_stale.clear()

    leads = await Leads.without_email_records()
    for lead in leads:
      async with in_transaction():
        email_content = {}
        for _ in range(3):
          try:
            response = await OPENAI.generate_response(
              f"""
              company_name: {lead.company_name}
              industry: {lead.industry}
              business_domain: {lead.business_domain}
              country: {lead.country}
              city: {lead.city}
              company_size_segment: {lead.company_size_segment}
              email_type: {lead.email_type}
              """
            )

            email_content = json.loads(response)
            if "subject" in email_content and "body" in email_content:
              break
          except Exception:
            pass
        else:
          continue

        await EMAIL.send_email(
          to=[lead.email],
          from_person=settings.RESEND_SENDER,
          subject=email_content["subject"],
          body=email_content["body"],
        )
        await EmailLeads.create(
          lead=lead,
          sent_at=datetime.now(UTC),
          email_subject=email_content["subject"],
          email_body=email_content["body"],
        )
      await asyncio.sleep(1)
