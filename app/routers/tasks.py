import asyncio
from fastapi import APIRouter, BackgroundTasks, HTTPException
from app.storage import create_task, get_task, task_queue
from app.tasks import send_email, sync_cpu_bound
from app.logger import logger

# 1. Роутер для email
notify_router = APIRouter(prefix="/notify", tags=["notifications"])

@notify_router.post("/email")
async def notify_email(email: str, message: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email, message)
    return {"status": "email will be sent in background"}

# 2. Роутер для длительных задач (теперь через очередь)
tasks_router = APIRouter(prefix="/tasks", tags=["long tasks"])

@tasks_router.post("/process")
async def start_processing(input_data: dict, callback_url: str = None):
    task_id = await create_task(callback_url=callback_url)  
    logger.info(f"New task created: {task_id} (callback: {callback_url})")
    await task_queue.put((task_id, input_data))
    return {"task_id": task_id, "status": "queued"}

@tasks_router.get("/{task_id}")
async def get_task_status(task_id: str):
    task = await get_task(task_id) 
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# 3. Запуск синхронного кода в отдельном потоке
@tasks_router.post("/compute")
async def compute_sync(data: dict):
    result = await asyncio.to_thread(sync_cpu_bound, data)
    return result