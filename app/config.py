# app/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict
import sys

class Settings(BaseSettings):
    """Loads Twilio configuration from the .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    # Twilio API Credentials
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_SANDBOX_NUMBER: str # e.g., whatsapp:+14155238886
    TARGET_PHONE: str           # e.g., +919876543210

    # Server Configuration (for later use)
    HOST: str = "0.0.0.0"
    PORT: int = 8000

# Instantiate the settings object to be imported across the application
try:
    settings = Settings()
except Exception as e:
    print(f"FATAL CONFIG ERROR: Could not load settings. Check your .env file format and ensure required variables are set. Details: {e}", file=sys.stderr)
    sys.exit(1)


if not all([settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN, settings.TWILIO_SANDBOX_NUMBER, settings.TARGET_PHONE]):
    raise ValueError("Missing critical Twilio API configuration in .env. Please check TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_SANDBOX_NUMBER, and TARGET_PHONE.")


# Simple utility function for logging
def get_config_summary() -> str:
    """Returns a summary of configured values (masking tokens)."""
    return (
        f"--- Configuration Summary (Twilio) ---\n"
        f"Account SID: {settings.TWILIO_ACCOUNT_SID[:8]}... (masked)\n"
        f"Auth Token: {settings.TWILIO_AUTH_TOKEN[:8]}... (masked)\n"
        f"Sandbox Number: {settings.TWILIO_SANDBOX_NUMBER}\n"
        f"Target Phone: {settings.TARGET_PHONE}\n"
        f"Host/Port: {settings.HOST}:{settings.PORT}\n"
        f"--------------------------------------"
    )