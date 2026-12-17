# config/settings.py

import json
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

_CONTACTS_FILE = Path(__file__).with_name("contacts.json")


def _load_contacts():
    """Read the email address book from config/contacts.json (not committed)."""
    if _CONTACTS_FILE.exists():
        with open(_CONTACTS_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}


class Config:
    # API keys are read from environment variables or a local .env file.
    # Copy .env.example to .env and fill in your own keys.
    WOLFRAM_APP_ID = os.getenv("WOLFRAM_APP_ID", "")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
    NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")

    # Email settings (use a Gmail app password, never your account password)
    EMAIL_FROM = os.getenv("EMAIL_FROM", "")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "")
    SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))

    # Address book: {"Name": "email@example.com"}, kept in config/contacts.json
    EMAIL_CONTACTS = _load_contacts()

    # Folder the music player reads from
    MUSIC_DIR = os.getenv("MUSIC_DIR", str(Path.home() / "Music"))

    # Available Functionalities
    FUNCTIONALITIES = [
        "Open Applications",
        "Search the Web",
        "Get Weather Information",
        "Play Music",
        "Stop Music",
        "Check System Status",
        "Set Reminders",
        "Send Email",
        "Get Latest News",
        "Take Screenshot",
    ]
