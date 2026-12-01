import aiosqlite
import os

DB_PATH = "vulnerabilities.db"

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS vulnerabilities (
                cve_id TEXT PRIMARY KEY,
                product TEXT,
                cvss_score REAL,
                summary TEXT,
                url TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()

async def is_new_vulnerability(cve_id: str) -> bool:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT 1 FROM vulnerabilities WHERE cve_id = ?", (cve_id,)) as cursor:
            row = await cursor.fetchone()
            return row is None

async def save_vulnerability(cve_id: str, product: str, cvss_score: float, summary: str, url: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT OR IGNORE INTO vulnerabilities (cve_id, product, cvss_score, summary, url)
            VALUES (?, ?, ?, ?, ?)
        """, (cve_id, product, cvss_score, summary, url))
        await db.commit()
