import imaplib
import email
import smtplib
from email.mime.text import MIMEText
from email.utils import parseaddr

from config import EMAIL_ID, APP_PASSWORD, IMAP_SERVER, SMTP_SERVER
from gemini_ai import generate_reply

LAST_SEEN_UID = None


def extract_body(msg):
    body = ""

    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                body += part.get_payload(decode=True).decode(errors="ignore")
    else:
        body = msg.get_payload(decode=True).decode(errors="ignore")

    return body.strip()


def initialize_last_seen_uid():
    global LAST_SEEN_UID

    imap = imaplib.IMAP4_SSL(IMAP_SERVER)
    imap.login(EMAIL_ID, APP_PASSWORD)
    imap.select("inbox")

    status, data = imap.uid("search", None, "ALL")
    uids = data[0].split()

    LAST_SEEN_UID = uids[-1] if uids else b"0"

    print("✅ LAST UID:", LAST_SEEN_UID.decode())
    imap.logout()


def auto_reply():
    global LAST_SEEN_UID

    imap = imaplib.IMAP4_SSL(IMAP_SERVER)
    imap.login(EMAIL_ID, APP_PASSWORD)
    imap.select("inbox")

    status, data = imap.uid("search", None, f"UID {LAST_SEEN_UID.decode()}:*")
    email_uids = data[0].split()

    for uid in email_uids:
        if uid <= LAST_SEEN_UID:
            continue

        status, msg_data = imap.uid("fetch", uid, "(RFC822)")
        msg = email.message_from_bytes(msg_data[0][1])

        # Prevent auto-reply loops
        if msg.get("Auto-Submitted") or msg.get("X-Auto-Response-Suppress"):
            LAST_SEEN_UID = uid
            continue

        sender = parseaddr(msg.get("From", ""))[1]
        subject = msg.get("Subject", "")

        body = extract_body(msg) or "Empty email"

        print("📩 Email from:", sender)

        reply_text = generate_reply(body)

        reply = MIMEText(reply_text)
        reply["From"] = EMAIL_ID
        reply["To"] = sender
        reply["Subject"] = "Re: " + subject

        smtp = smtplib.SMTP_SSL(SMTP_SERVER, 465)
        smtp.login(EMAIL_ID, APP_PASSWORD)
        smtp.send_message(reply)
        smtp.quit()

        LAST_SEEN_UID = uid
        print("✅ Replied successfully")

    imap.logout()
