from fastapi import FastAPI
from app.config import settings
from app.routers import notify_router, tasks_router, websocket_router
from app.tasks import queue_worker
import asyncio

app = FastAPI(title=settings.app_name)

app.include_router(notify_router)
app.include_router(tasks_router)
app.include_router(websocket_router)

@app.on_event("startup")
async def start_worker():
    asyncio.create_task(queue_worker())

@app.get("/")
async def root():
    return {"message": "Hello, Async FastAPI!"}