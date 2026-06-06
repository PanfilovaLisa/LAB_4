import unittest
from src.TaskQueue import TaskQueue
from src.Task import Task

class TestTaskQueue(unittest.TestCase):
    def setUp(self):
        Task.id_count = 0
        self.queue = TaskQueue()
        self.task1 = Task.Task("Task 1", 2)
        self.task2 = Task.Task("Task 2", 1)
        self.task3 = Task.Task("Task 3", 3)

    def test_add_and_len(self):
        self.assertEqual(len(self.queue), 0)
        
        self.queue.add(self.task1)
        self.assertEqual(len(self.queue), 1)
        
        self.queue.add(self.task2)
        self.queue.add(self.task3)
        self.assertEqual(len(self.queue), 3)

    def test_iteration(self):
        self.queue.add(self.task1)
        self.queue.add(self.task2)
        
        tasks = []
        for task in self.queue:
            tasks.append(task)
        
        self.assertEqual(len(tasks), 2)

    def test_multiple_iterations(self):
        self.queue.add(self.task1)
        self.queue.add(self.task2)
        
        first_pass = [t for t in self.queue]
        second_pass = [t for t in self.queue]
        
        self.assertEqual(len(first_pass), 2)
        self.assertEqual(len(second_pass), 2)

    def test_filter(self):
        self.queue.add(self.task1)
        self.queue.add(self.task2)
        self.queue.add(self.task3)
        
        filtered = self.queue.filter(lambda t: t.priority >= 2)
        filtered_list = list(filtered)
        
        self.assertEqual(len(filtered_list), 2)

    def test_empty_queue(self):
        self.assertEqual(len(self.queue), 0)
        self.assertEqual(list(self.queue), [])