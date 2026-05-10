from datetime import datetime, timedelta
from typing import List
from .models import Task, ScheduledBlock, BlockType, Priority

def schedule_tasks(tasks: List[Task], start_time: datetime = None) -> List[ScheduledBlock]:
    if not start_time:
        start_time = datetime.now()

    # Sort tasks: Priority first (High > Medium > Low), then by deadline
    priority_map = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}

    # Filter only non-completed tasks
    pending_tasks = [t for t in tasks if not t.completed]

    sorted_tasks = sorted(
        pending_tasks,
        key=lambda t: (priority_map.get(t.priority, 2), t.deadline or datetime.max)
    )

    scheduled_blocks = []
    current_time = start_time
    accumulated_work_time = 0

    for task in sorted_tasks:
        # Check if we need a recovery block before starting this task
        # "Automatically inserts a 15-minute 'Recovery Block' after every 120 minutes of work."
        if accumulated_work_time >= 120:
            recovery_block = ScheduledBlock(
                title="Recovery Block",
                type=BlockType.RECOVERY,
                start_time=current_time,
                end_time=current_time + timedelta(minutes=15)
            )
            scheduled_blocks.append(recovery_block)
            current_time += timedelta(minutes=15)
            accumulated_work_time = 0

        # Determine how much of the task we can fit before the next break
        # or if we should just schedule the whole task.
        # For simplicity, if a task is long, we might split it or just schedule it and then break.
        # The prompt says "after every 120 minutes of work".

        task_duration = task.duration

        # If task itself is longer than remaining time to break, we could split it.
        # But let's keep it simple first: schedule task, then check accumulated time.

        work_block = ScheduledBlock(
            title=task.title,
            type=BlockType.WORK,
            start_time=current_time,
            end_time=current_time + timedelta(minutes=task_duration),
            task_id=task.id
        )
        scheduled_blocks.append(work_block)
        current_time += timedelta(minutes=task_duration)
        accumulated_work_time += task_duration

        # If we reached or exceeded 120 minutes after this task, next one will trigger recovery.
        # (Already handled at start of loop, but let's be precise)

    return scheduled_blocks
