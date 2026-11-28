import asyncio
import time
from app.storage import update_task, task_queue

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

async def queue_worker():
    """Бесконечный воркер, который берёт задачи из очереди и выполняет их по одной."""
    while True:
        task_id, input_data = await task_queue.get()
        try:
            await long_running_task(task_id, input_data)
        except Exception as e:
            update_task(task_id, "error", {"error": str(e)})
        finally:
            task_queue.task_done()