import resend


class Email:
  def __init__(self, api_key: str):
    resend.api_key = api_key

  async def send_email(self, to: list[str], from_person: str, subject: str, body: str):
    resp = await resend.Emails.send_async(
      {"from": from_person, "to": to, "subject": subject, "text": body}
    )
    return resp
