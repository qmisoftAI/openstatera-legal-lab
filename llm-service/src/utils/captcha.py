# Legal Reasoning Lab: modified 2026-12-29; offline derivative. See FORK-CHANGES.md.
"""Local-only deployment; no external CAPTCHA service."""
import os
from models.chat_request import ChatRequest

async def verify_captcha(req: ChatRequest) -> bool:
    if os.getenv("CAPTCHA_API_KEY") or os.getenv("FRIENDLY_CAPTCHA_SITEKEY"):
        raise RuntimeError("Offline-Betrieb: externe CAPTCHA-Konfiguration entfernen")
    return True
