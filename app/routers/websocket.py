from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.storage import get_task
import asyncio
from app.logger import logger

router = APIRouter(tags=["websocket"])

@router.websocket("/ws/task/{task_id}")
async def websocket_task_status(websocket: WebSocket, task_id: str):
    await websocket.accept()
    logger.info(f"WebSocket connected for task: {task_id}")
    try:
        while True:
            task = await get_task(task_id)
            task = get_task(task_id)
            if not task:
                await websocket.send_json({"error": "Task not found"})
                break
            
            await websocket.send_json(task)
            
            if task["status"] in ("completed", "error"):
                break
                
            await asyncio.sleep(1)  # интервал опроса хранилища
    except WebSocketDisconnect:
        logger.info(f"WebSocket disconnected for task: {task_id}")