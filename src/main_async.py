import asyncio
import sys
from src.Task import Task
from src.AsyncTaskQueue import AsyncTaskQueue
from src.executor import AsyncExecutor
from src.log import AsyncLogger
from src.task_handler import handle_task
from src.api import api

async def main():
    logger = AsyncLogger("async_log.txt")
    await logger.start()
    
    await logger.info("Запуск асинхронной системы обработки задач")
    
    source = api.ApiSource()
    task_queue_from_source = source.get_tasks()
    
    queue = AsyncTaskQueue()
    executor = AsyncExecutor(queue, logger)
    
    executor.register_handler(handle_task)
    
    executor_task = asyncio.create_task(executor.run())
    
    for task in task_queue_from_source:
        await queue.put(task)
        await logger.info(f"Задача {task.id} добавлена в очередь")
    
    print(f"\nЗадач в очереди: {queue.qsize()}")
    
    while not queue.empty():
        await asyncio.sleep(0.5)
    
    await executor.stop()
    executor_task.cancel()
    await logger.stop()
    
    print("\nВсе задачи обработаны")

if __name__ == "__main__":
    asyncio.run(main())