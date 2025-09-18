# db.py

import os
import asyncpg
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
TARGET_DB = os.getenv("POSTGRES_DB")

ADMIN_DSN = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/postgres?sslmode=disable"
)
TARGET_DSN = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{TARGET_DB}?sslmode=disable"


async def get_pool():
    # Ensure target DB exists without recreating if present
    conn = await asyncpg.connect(ADMIN_DSN)
    try:
        await conn.execute(f"CREATE DATABASE {TARGET_DB}")
    except asyncpg.DuplicateDatabaseError:
        # Database already exists; ignore
        pass
    finally:
        await conn.close()

    # Connect to target DB
    return await asyncpg.create_pool(dsn=TARGET_DSN)
