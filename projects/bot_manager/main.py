from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from models import BotConfig, ChatRequest
from agent import BotAgent
import dotenv
import httpx
import os

dotenv.load_dotenv()

app = FastAPI(title="Bot Manager")

bots: dict[str, BotAgent] = {}


async def fetch_business_prompt(business_id: str) -> str:
    base_url = os.getenv("BACKEND_API_BASE_URL", "http://localhost:8081")
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{base_url}/businesses/{business_id}")
        resp.raise_for_status()
        return resp.json()["prompt"]



# Create new bot — bot_id is the business_id, prompt is fetched from backend
@app.post("/bots/{bot_id}/start")
async def start_bot(bot_id: str, config: BotConfig = BotConfig()):
    if bot_id in bots:
        raise HTTPException(409, "Bot already running")
    try:
        config.system_prompt = await fetch_business_prompt(bot_id)
    except httpx.HTTPStatusError as e:
        raise HTTPException(e.response.status_code, f"Failed to fetch business: {e}")
    except httpx.RequestError as e:
        raise HTTPException(502, f"Backend unreachable: {e}")
    bots[bot_id] = BotAgent(config)
    return {"status": "started", "bot_id": bot_id}


# Send a message to bot and receive response in stream
@app.post("/bots/{bot_id}/chat")
async def chat(bot_id: str, req: ChatRequest):
    bot = bots.get(bot_id)
    if not bot:
        raise HTTPException(404, "Bot not found")

    async def stream():
        async for chunk in bot.stream(req.message):
            yield f"data: {chunk}\n\n"

    return StreamingResponse(stream(), media_type="text/event-stream")


# Reload bot -> re-fetch prompt from backend and recreate
@app.post("/bots/{bot_id}/reload")
async def reload_bot(bot_id: str, config: BotConfig = BotConfig()):
    bot = bots.get(bot_id)
    if not bot:
        raise HTTPException(404, "Bot not found")
    try:
        config.system_prompt = await fetch_business_prompt(bot_id)
    except httpx.HTTPStatusError as e:
        raise HTTPException(e.response.status_code, f"Failed to fetch business: {e}")
    except httpx.RequestError as e:
        raise HTTPException(502, f"Backend unreachable: {e}")
    bot.reload(config)
    return {"status": "reloaded", "bot_id": bot_id}


# Delete bot
@app.delete("/bots/{bot_id}")
async def stop_bot(bot_id: str):
    bots.pop(bot_id, None)
    return {"status": "stopped", "bot_id": bot_id}


# Get list of bots
@app.get("/bots")
async def list_bots():
    return {"bots": list(bots.keys())}
