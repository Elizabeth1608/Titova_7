import asyncio
from fastapi import APIRouter, BackgroundTasks, HTTPException
from app.storage import create_task, get_task
from app.tasks import send_email, long_running_task, sync_cpu_bound

# 1. Роутер для email (Задание 2)
notify_router = APIRouter(prefix="/notify", tags=["notifications"])

@notify_router.post("/email")
async def notify_email(email: str, message: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email, message)
    return {"status": "email will be sent in background"}


# 2. Роутер для длительных задач (Задание 3) 
tasks_router = APIRouter(prefix="/tasks", tags=["long tasks"])

@tasks_router.post("/process")
async def start_processing(input_data: dict, background_tasks: BackgroundTasks):
    task_id = create_task()
    background_tasks.add_task(long_running_task, task_id, input_data)
    return {"task_id": task_id}

@tasks_router.get("/{task_id}")
async def get_task_status(task_id: str):
    task = get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# 3. Запуск синхронного кода в асинхронном контексте (Задание 4)
@tasks_router.post("/compute")
async def compute_sync(data: dict):
    result = await asyncio.to_thread(sync_cpu_bound, data)
    return result