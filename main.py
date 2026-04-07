from email_utils import auto_reply, initialize_last_seen_uid
from config import CHECK_INTERVAL
import time

print("🚀 Gemini Auto-Reply System Started...")

initialize_last_seen_uid()

while True:
    try:
        auto_reply()
    except Exception as e:
        print("❌ Error:", e)

    time.sleep(CHECK_INTERVAL)
