import os
from functools import lru_cache
from dotenv import load_dotenv

@lru_cache(maxsize=1)
def get_settings() -> dict:
    load_dotenv()
    host = os.getenv("AGENT_HOST", "127.0.0.1")
    port = os.getenv("HEALTHCARE_AGENT_PORT", "9996")
    url = os.getenv("HEALTHCARE_AGENT_URL", f"http://{host}:{port}")
    timeout_seconds = int(os.getenv("APP_TIMEOUT_SECONDS", "120"))
    return {
        "agent_name": os.getenv("HEALTHCARE_AGENT_NAME", "HealthcareAgent"),
        "agent_url": url.rstrip("/"),
        "timeout_seconds": timeout_seconds,
        "app_title": "Healthcare Concierge",
    }

