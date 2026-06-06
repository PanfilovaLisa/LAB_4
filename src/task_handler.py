import asyncio
from src.Task import Task

async def handle_task(task: Task) -> None:
    """Простой обработчик задачи"""
    print(f"Обработка задачи № {task.id}: {task.payload}")
    await asyncio.sleep(0.5)
    print(f"Задача № {task.id} выполнена")