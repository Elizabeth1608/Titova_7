import json
import asyncio
from uuid import uuid4
from typing import Any, Optional
import redis.asyncio as redis
from app.logger import logger

# Подключение к Redis
redis_client = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

TTL = 3600  # 1 час

task_queue: asyncio.Queue = asyncio.Queue()

async def create_task(callback_url: str = None) -> str:
    task_id = str(uuid4())
    data = {
        "status": "pending",
        "result": None,
        "callback_url": callback_url
    }
    await redis_client.set(f"task:{task_id}", json.dumps(data), ex=TTL)
    logger.info(f"Task {task_id} saved to Redis")
    return task_id

async def update_task(task_id: str, status: str, result: Any = None):
    key = f"task:{task_id}"
    raw = await redis_client.get(key)
    if raw:
        data = json.loads(raw)
        data["status"] = status
        if result is not None:
            data["result"] = result
        await redis_client.set(key, json.dumps(data), ex=TTL)
        logger.info(f"Task {task_id} updated in Redis: {status}")

async def get_task(task_id: str) -> Optional[dict]:
    raw = await redis_client.get(f"task:{task_id}")
    if raw:
        return json.loads(raw)
    return None