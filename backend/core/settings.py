from .environ import ENV
from utils import eddsa
from pathlib import Path

TOTP_SECRET_KEY = ENV.get("TOTP_SECRET_KEY")
MYSQL_CONN_URI = ENV.get("MYSQL_CONN_URI")
EDDSA_KEY = eddsa.EdDSA(ENV.get("EDDSA_PRIVATE_KEY"))
RESEND_API_KEY = ENV.get("RESEND_API_KEY")
RESEND_SENDER = ENV.get("RESEND_SENDER")
OPENAI_API_KEY = ENV.get("OPENAI_API_KEY")
OPENAI_BASE_URL = ENV.get("OPENAI_BASE_URL")

ACCESS_TOKEN_EXPIRY = 30 * 24 * 3600  # 30 days

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)
