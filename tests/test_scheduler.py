import unittest
from datetime import datetime, timedelta
from backend.models import Task, Priority, BlockType
from backend.scheduler import schedule_tasks

class TestScheduler(unittest.TestCase):
    def test_basic_scheduling(self):
        tasks = [
            Task(id=1, title="Task 1", duration=60, priority=Priority.HIGH),
            Task(id=2, title="Task 2", duration=30, priority=Priority.MEDIUM),
        ]
        start_time = datetime(2024, 1, 1, 9, 0)
        schedule = schedule_tasks(tasks, start_time=start_time)

        self.assertEqual(len(schedule), 2)
        self.assertEqual(schedule[0].title, "Task 1")
        self.assertEqual(schedule[0].start_time, start_time)
        self.assertEqual(schedule[1].title, "Task 2")
        self.assertEqual(schedule[1].start_time, start_time + timedelta(minutes=60))

    def test_priority_sorting(self):
        tasks = [
            Task(id=1, title="Low Task", duration=30, priority=Priority.LOW),
            Task(id=2, title="High Task", duration=30, priority=Priority.HIGH),
        ]
        schedule = schedule_tasks(tasks)
        self.assertEqual(schedule[0].title, "High Task")
        self.assertEqual(schedule[1].title, "Low Task")

    def test_recovery_block_insertion(self):
        # 130 minutes total work should trigger a recovery block after 120 minutes
        tasks = [
            Task(id=1, title="Work 1", duration=60, priority=Priority.HIGH),
            Task(id=2, title="Work 2", duration=70, priority=Priority.HIGH),
            Task(id=3, title="Work 3", duration=30, priority=Priority.HIGH),
        ]
        schedule = schedule_tasks(tasks)

        # Block 1: Work 1 (60m) -> Acc: 60m
        # Block 2: Work 2 (70m) -> Acc: 130m
        # Before Block 3: Acc >= 120 -> Insert Recovery (15m)
        # Block 4: Work 3 (30m)

        self.assertEqual(len(schedule), 4)
        self.assertEqual(schedule[2].type, BlockType.RECOVERY)
        self.assertEqual(schedule[3].title, "Work 3")

if __name__ == "__main__":
    unittest.main()
