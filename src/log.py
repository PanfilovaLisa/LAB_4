import logging
import asyncio
from datetime import datetime

def get_log():
    logging.basicConfig(level=logging.INFO, filename='shell.log', format='%(asctime)s %(message)s')
    return

def log_in(line):
    """Делает запись в файле shell.log (синхронно)"""
    logging.info(line)
    return


class AsyncLogger:
    def __init__(self, filename: str = "shell.log"):
        self.filename = filename
        self._queue = asyncio.Queue()
        self._task = None
    
    async def start(self):
        self._task = asyncio.create_task(self._write_loop())
    
    async def _write_loop(self):
        while True:
            message = await self._queue.get()
            with open(self.filename, "a", encoding="utf-8") as f:
                f.write(message + "\n")
    
    async def log(self, message: str):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        await self._queue.put(f"[{timestamp}] {message}")
    
    async def info(self, message: str):
        await self.log(f"INFO: {message}")
    
    async def error(self, message: str):
        await self.log(f"ERROR: {message}")
    
    async def stop(self):
        if self._task:
            self._task.cancel()