import unittest
from src.api import api
from src.Task import Task

class TestApiSource(unittest.TestCase):
    def setUp(self):
        Task.id_count = 0

    def test_get_tasks_returns_queue(self):
        source = api.ApiSource()
        result = source.get_tasks()
        
        from src.TaskQueue import TaskQueue
        self.assertIsInstance(result, TaskQueue)