# db.py

import os
import asyncpg
from dotenv import load_dotenv

load_dotenv()

# Core settings
DB_HOST     = os.getenv("DB_HOST")
DB_PORT     = os.getenv("DB_PORT", "5432")
DB_USER     = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
TARGET_DB   = os.getenv("POSTGRES_DB")

# Allow override of full DSN via env
TARGET_DSN = os.getenv(
    "TARGET_DSN",
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{TARGET_DB}?sslmode=disable"
)
ADMIN_DSN = os.getenv(
    "ADMIN_DSN",
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/postgres?sslmode=disable"
)

async def get_pool():
    # Ensure target DB exists
    conn = await asyncpg.connect(ADMIN_DSN)
    try:
        await conn.execute(f"CREATE DATABASE {TARGET_DB}")
    except asyncpg.DuplicateDatabaseError:
        pass
    finally:
        await conn.close()

    # Connect to target DB
    return await asyncpg.create_pool(dsn=TARGET_DSN)
