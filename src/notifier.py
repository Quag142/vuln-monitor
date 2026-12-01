import os
import aiohttp
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

async def send_telegram_alert(cve_id: str, product: str, cvss_score: float, summary: str, url: str):
    """
    Sends a formatted vulnerability alert to a Telegram chat using Telegram Bot API.
    """
    if not BOT_TOKEN or not CHAT_ID:
        print("Error: BOT_TOKEN or CHAT_ID is not set in environment variables.")
        return

    # Set severity label and emoji based on CVSS score
    if cvss_score >= 9.0:
        severity_label = "🚨 CRITICAL"
    elif cvss_score >= 7.0:
        severity_label = "⚠️ HIGH"
    else:
        severity_label = "ℹ️ MEDIUM/LOW"

    # Format message using HTML style
    message = (
        f"<b>{severity_label} Vulnerability Detected!</b>\n\n"
        f"🔹 <b>CVE ID:</b> {cve_id}\n"
        f"🔹 <b>Product:</b> {product}\n"
        f"🔹 <b>CVSS Score:</b> {cvss_score}\n\n"
        f"📖 <b>Summary:</b> {summary}\n\n"
        f"🔗 <a href='{url}'>View Advisory Details</a>"
    )

    telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }

    async with aiohttp.ClientSession() as session:
        try:
            async with session.post(telegram_url, json=payload, timeout=10) as response:
                if response.status != 200:
                    response_text = await response.text()
                    print(f"Failed to send Telegram alert: {response.status} - {response_text}")
                else:
                    print(f"Alert sent successfully for {cve_id}!")
        except Exception as e:
            print(f"An error occurred while sending Telegram alert: {e}")
