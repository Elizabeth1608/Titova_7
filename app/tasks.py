import asyncio
import time
import httpx
from app.storage import update_task, get_task, task_queue
from app.logger import logger

# Функция для Задания 2 (Email)
def send_email(email: str, message: str):
    # Имитация отправки email (синхронная операция)
    time.sleep(2)  # симуляция работы SMTP
    print(f"Email sent to {email}: {message}")

# Функции для Задания 3 (Длительная задача)
async def long_running_task(task_id: str, input_data: dict):
    try:
        total_steps = 10
        for step in range(1, total_steps + 1):
            await asyncio.sleep(1)  
            update_task(task_id, "running", {"progress": step, "total": total_steps})
        
        result = {"output": f"Processed {input_data.get('name', 'unknown')}"}
        update_task(task_id, "completed", result)
    except Exception as e:
        update_task(task_id, "error", {"error": str(e)})

def sync_cpu_bound(data: dict) -> dict:
    time.sleep(3)  # блокирующий вызов
    return {"computed": data.get("value", 0) * 2}

async def send_callback(task_id: str):
    task = get_task(task_id)
    if not task or not task.get("callback_url"):
        return
    
    url = task["callback_url"]
    payload = {
        "task_id": task_id,
        "status": task["status"],
        "result": task["result"]
    }
    
    # 3 попытки отправить коллбэк
    for attempt in range(3):
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(url, json=payload, timeout=5)
                print(f"Callback sent to {url} -> Status: {response.status_code}")
                return
        except Exception as e:
            print(f"Callback attempt {attempt + 1} failed: {e}")
            await asyncio.sleep(2) # пауза перед повтором
            
    print(f"Failed to send callback to {url} after 3 attempts")

# Воркер очереди
async def queue_worker():
    while True:
        task_id, input_data = await task_queue.get()
        try:
            await long_running_task(task_id, input_data)
            await send_callback(task_id)  
        except Exception as e:
            update_task(task_id, "error", {"error": str(e)})
            await send_callback(task_id)
        finally:
            task_queue.task_done()
            
# В send_email:
    logger.info(f"Email sent to {email}: {message}")

# В send_callback:
    logger.info(f"Callback sent to {url} -> Status: {response.status_code}")
    logger.error(f"Callback attempt {attempt + 1} failed: {e}")
    logger.error(f"Failed to send callback to {url} after 3 attempts")