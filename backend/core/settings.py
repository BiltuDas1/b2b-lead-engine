from .environ import ENV
from utils import eddsa

TOTP_SECRET_KEY = ENV.get("TOTP_SECRET_KEY")
# POSTGRES_CONN_URI = ENV.get("POSTGRES_CONN_URI")
EDDSA_KEY = eddsa.EdDSA(ENV.get("EDDSA_PRIVATE_KEY"))

ACCESS_TOKEN_EXPIRY = 30 * 24 * 3600  # 30 days
