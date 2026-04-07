import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_ID = os.getenv("EMAIL_ID")
APP_PASSWORD = os.getenv("APP_PASSWORD")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

IMAP_SERVER = "imap.gmail.com"
SMTP_SERVER = "smtp.gmail.com"
CHECK_INTERVAL = 30
