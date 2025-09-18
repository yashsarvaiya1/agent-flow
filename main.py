# main.py

from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from app.core.db import get_pool
from app.agents.basic_chatbot.agent import router as chatbot_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db_pool = await get_pool()
    yield
    await app.state.db_pool.close()

app = FastAPI(title="LangGraph Agents API", version="1.0.0", lifespan=lifespan)
app.include_router(chatbot_router, prefix="/basic-chatbot", tags=["Basic Chatbot"])

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/db_healthcheck")
async def db_healthcheck():
    try:
        async with app.state.db_pool.acquire() as conn:
            await conn.execute("SELECT 1")
        return {"db_status": "connected"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
