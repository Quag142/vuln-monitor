

# Vuln-Monitor Bot

A lightweight, asynchronous security monitoring tool designed to track the latest vulnerabilities (CVEs) for Linux and other key technologies from the GitHub Advisories database and instantly alert via Telegram.

## Features
- Asynchronous Architecture: Built with Python, asyncio, and aiohttp for high-performance and non-blocking API requests.
- Persistent Storage: Uses aiosqlite to store processed vulnerabilities and prevent duplicate notifications.
- Telegram Alerts: Delivers instant, severity-categorized alerts using the Telegram Bot API.
- Automated CI/CD: Runs seamlessly on a schedule via GitHub Actions.
- Secure by Design: Strictly separates secrets using environment variables (.env) and GitHub Secrets.

---

## Tech Stack
- Language: Python 3.10+
- Libraries: aiohttp, aiosqlite, python-dotenv
- Database: SQLite
- Automation: GitHub Actions
- API: GitHub Advisory Database

---

## Local Installation & Setup

1. Clone the repository:
   git clone [https://github.com/your-username/vuln-monitor.git](https://github.com/your-username/vuln-monitor.git)
   cd vuln-monitor

2. Install dependencies:
   pip install -r requirements.txt

3. Configure environment variables:
   Create a .env file in the root directory and add your credentials:
   BOT_TOKEN=your_telegram_bot_token_here
   CHAT_ID=your_telegram_chat_id_here

4. Run the monitor:
   python main.py

---

## GitHub Actions Automation
To run the monitor automatically on a schedule:
1. Push your code to a GitHub repository.
2. Go to Settings -> Secrets and variables -> Actions in your repository.
3. Add BOT_TOKEN and CHAT_ID as repository secrets.
4. The workflow in .github/workflows/check.yml will automatically check for vulnerabilities every 6 hours or upon manual dispatch.
