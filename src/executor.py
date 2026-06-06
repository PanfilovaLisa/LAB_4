import asyncio
from src.Task import Task
from src.log import AsyncLogger

class AsyncExecutor:
    def __init__(self, queue, logger: AsyncLogger):
        self._queue = queue
        self._logger = logger
        self._handler = None
        self._running = False
    
    def register_handler(self, handler) -> None:
        """Регистрирует функцию-обработчик задач"""
        self._handler = handler
    
    async def run(self) -> None:
        self._running = True
        await self._logger.info("Исполнитель запущен")
        
        while self._running:
            try:
                task = await self._queue.get()
                await self._process_task(task)
            except asyncio.CancelledError:
                break
            except Exception as e:
                await self._logger.error(f"Критическая ошибка: {e}")
        
        await self._logger.info("Исполнитель остановлен")
    
    async def _process_task(self, task: Task) -> None:
        try:
            if self._handler is None:
                raise ValueError("Не зарегистрирован обработчик задач")
            
            await self._logger.info(f"Начало обработки задачи {task.id}")
            await self._handler(task)
            await self._logger.info(f"Задача {task.id} успешно обработана")
            
        except Exception as e:
            await self._logger.error(f"Ошибка при обработке задачи {task.id}: {e}")
    
    async def stop(self) -> None:
        self._running = False