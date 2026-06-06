import unittest 
from src.Task import Task
from src.Exceptions import *

class TestTask(unittest.TestCase):
    def setUp(self):
        self.task = Task.Task("TestTask", 1)

    
    def test_status_type(self):
        with self.assertRaises(TypeError):
            self.task.status='e'

    
    def test_status_value(self):
        with self.assertRaises(InvalidStatus):
            self.task.status=10


    def test_priority_type(self):
        with self.assertRaises(TypeError):
            self.task.priority='max'


    def test_priority_value(self):
        with self.assertRaises(InvalidPriorityLevel):
            self.task.priority=10
            

    def test_status_changes(self):
        self.task.status=0
        self.assertEqual(self.task.start_time, 0)
        self.assertEqual(self.task.end_time, 0)

        self.task.status=1
        self.assertNotEqual(self.task.start_time, 0)
        self.assertEqual(self.task.end_time, 0)

        self.task.status=2
        self.assertNotEqual(self.task.start_time, 0)
        self.assertNotEqual(self.task.end_time, 0)

    def test_id_auto_increment(self):
        Task.id_count = 0
        task1 = Task.Task("First", 2)
        task2 = Task.Task("Second", 3)
        task3 = Task.Task("Third", 1)
        
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_payload_any_type(self):
        task_str = Task.Task("string payload", 2)
        task_int = Task.Task(12345, 2)
        task_list = Task.Task([1, 2, 3], 2)
        task_dict = Task.Task({"key": "value"}, 2)
        
        self.assertEqual(task_str.payload, "string payload")
        self.assertEqual(task_int.payload, 12345)
        self.assertEqual(task_list.payload, [1, 2, 3])
        self.assertEqual(task_dict.payload, {"key": "value"})

    def test_make_time_exists(self):
        self.assertIsNotNone(self.task.make_time)

    def test_duration_zero_when_not_started(self):
        self.assertEqual(self.task.duration, 0)

    def test_status_string_representation(self):
        self.task.status = 0
        self.assertEqual(self.task.status, "NotStarted")
        
        self.task.status = 1
        self.assertEqual(self.task.status, "InWork")
        
        self.task.status = 2
        self.assertEqual(self.task.status, "Finished")