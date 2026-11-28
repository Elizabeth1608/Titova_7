import asyncio
import time


async def long_task_async(task_id: str, seconds: int = 5) -> str:
    """Асинхронная имитация длительной задачи."""
    await asyncio.sleep(seconds)
    return f"Task {task_id} completed after {seconds}s"


def long_task_sync(task_id: str, seconds: int = 3) -> str:
    """Синхронная имитация длительной задачи (блокирует поток)."""
    time.sleep(seconds)
    return f"Sync task {task_id} completed after {seconds}s"