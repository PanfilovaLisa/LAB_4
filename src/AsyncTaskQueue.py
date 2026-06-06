import asyncio
from typing import Any

class AsyncTaskQueue:
    def __init__(self):
        self._queue = asyncio.Queue()
    
    async def put(self, task: Any) -> None:
        await self._queue.put(task)
    
    async def get(self) -> Any:
        return await self._queue.get()
    
    def qsize(self) -> int:
        return self._queue.qsize()
    
    def empty(self) -> bool:
        return self._queue.empty()