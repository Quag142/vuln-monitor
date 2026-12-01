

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

## Project Structure
- main.py: The core entry point that orchestrates asynchronous vulnerability checks, database management, and alert dispatching.
- src/fetcher.py: Handles high-performance asynchronous requests to the GitHub Advisories API with built-in error handling, CVSS score sanitization, and parsing.
- src/database.py: Manages local data persistence using aiosqlite to store processed CVEs and prevent duplicate alerts.
- src/notifier.py: Integrates with the Telegram Bot API to deliver formatted notifications with error management.
- .github/workflows/check.yml: Defines the CI/CD pipeline for automated cloud execution via GitHub Actions.
- requirements.txt: Lists all essential Python package dependencies.

---

## Local Installation & Setup

1. Clone the repository:
   ```bash
   git clone [https://github.com/your-username/vuln-monitor.git](https://github.com/your-username/vuln-monitor.git)
   cd vuln-monitor

2.Create and activate a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate
```
3.Install dependencies:
```bash
pip install -r requirements.txt
Configure environment variables:
Create a .env file in the root directory in UTF-8 encoding without BOM and add your credentials:
```
4.Configure environment variables:
Create a .env file in the root directory in UTF-8 encoding without BOM and add your credentials:
```Фрагмент кода
BOT_TOKEN=your_telegram_bot_token_here
CHAT_ID=your_telegram_chat_id_here
Run the monitor:
```
5.Run the monitor:
```Bash
python main.py
```
GitHub Actions Automation
To run the monitor automatically on a schedule:

Push your code to a GitHub repository.

Go to Settings -> Secrets and variables -> Actions in your repository.

Add BOT_TOKEN and CHAT_ID as repository secrets.

The workflow in .github/workflows/check.yml will automatically check for vulnerabilities every 6 hours or upon manual dispatch.
