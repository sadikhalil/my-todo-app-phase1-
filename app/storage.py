"""In-memory storage for Todo tasks."""

from datetime import datetime
from uuid import uuid4
from typing import Optional


# In-memory task storage
tasks = {}


class Task:
    """Task model for storing todo items."""

    def __init__(self, title: str, date: Optional[str] = None, note: Optional[str] = None):
        self.id = str(uuid4())
        self.title = title
        self.date = date
        self.note = note
        self.completed = False
        self.created_at = datetime.now().isoformat()

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "date": self.date,
            "note": self.note,
            "completed": self.completed,
            "created_at": self.created_at
        }


def get_all_tasks():
    """Get all tasks from storage."""
    return [task.to_dict() for task in tasks.values()]


def get_task(task_id: str):
    """Get a specific task by ID."""
    return tasks.get(task_id)


def add_task(title: str, date: Optional[str] = None, note: Optional[str] = None):
    """Add a new task to storage."""
    task = Task(title=title, date=date, note=note)
    tasks[task.id] = task
    return task


def delete_task(task_id: str):
    """Delete a task from storage."""
    if task_id in tasks:
        del tasks[task_id]
        return True
    return False


def update_task(task_id: str, title: Optional[str] = None, date: Optional[str] = None, note: Optional[str] = None):
    """Update an existing task."""
    if task_id in tasks:
        task = tasks[task_id]
        if title:
            task.title = title
        if date is not None:
            task.date = date
        if note is not None:
            task.note = note
        return task
    return None


def mark_complete(task_id: str, completed: bool = True):
    """Mark a task as complete or incomplete."""
    if task_id in tasks:
        tasks[task_id].completed = completed
        return tasks[task_id]
    return None
