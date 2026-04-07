import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")


def generate_reply(email_body):
    print("🤖 Gemini generating reply...")

    prompt = ( 
        "You are a real person replying to an email, not a bot.\n"
        "Write a short, natural, friendly reply like a human would.\n"
        "Tone: polite, calm, and conversational.\n"
        "Keep it to 1–2 sentences.\n"
        "Do not ask questions.\n\n"
        f"Email:\n{email_body[:300]}"
    )

    try:
        response = model.generate_content(prompt)
        if response and response.text:
            return response.text.strip()
    except Exception as e:
        print("⚠️ Gemini error:", e)

    return "Thank you for your email. We have received your message."
