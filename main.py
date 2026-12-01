import asyncio
from src.fetcher import fetch_latest_vulnerabilities
from src.database import init_db, is_new_vulnerability, save_vulnerability
from src.notifier import send_telegram_alert

async def main():
    print("Starting vulnerability check...")
    
    # 1. Initialize the database (creates table if it doesn't exist)
    await init_db()
    
    # 2. Fetch latest vulnerabilities from GitHub Advisories API
    vulnerabilities = await fetch_latest_vulnerabilities()
    
    if not vulnerabilities:
        print("No vulnerabilities fetched or an error occurred.")
        return

    new_count = 0

    # 3. Process each vulnerability
    for vuln in vulnerabilities:
        cve_id = vuln["cve_id"]
        product = vuln["product"]
        cvss_score = vuln["cvss_score"]
        summary = vuln["summary"]
        url = vuln["url"]

        # 4. Check if this vulnerability is already stored in the database
        if await is_new_vulnerability(cve_id):
            # Save to database to prevent duplicate alerts
            await save_vulnerability(cve_id, product, cvss_score, summary, url)
            
            # Send alert to Telegram
            await send_telegram_alert(cve_id, product, cvss_score, summary, url)
            
            new_count += 1
            # Small delay to avoid hitting Telegram API rate limits
            await asyncio.sleep(0.5)

    print(f"Check completed. Found and processed {new_count} new vulnerabilities.")

if __name__ == "__main__":
    asyncio.run(main())
