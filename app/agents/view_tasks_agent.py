"""View Tasks Agent - Handles viewing and listing tasks."""

from app import storage


class ViewTasksAgent:
    """Agent responsible for viewing tasks.

    Responsibilities:
    - List all tasks
    - View a single task by ID
    - Filter tasks by completion status

    Limitations:
    - Must not modify, add, or delete tasks
    """

    def __init__(self):
        self.name = "ViewTasksAgent"

    def get_all_tasks(self) -> dict:
        """Get all tasks from storage.

        Returns:
            dict with success status and list of tasks
        """
        tasks = storage.get_all_tasks()

        return {
            "success": True,
            "message": f"Found {len(tasks)} task(s)",
            "tasks": tasks,
            "count": len(tasks)
        }

    def get_task_by_id(self, task_id: str) -> dict:
        """Get a specific task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            dict with success status and task data or error message
        """
        task = storage.get_task(task_id)

        if not task:
            return {
                "success": False,
                "message": "Task not found"
            }

        return {
            "success": True,
            "message": "Task found",
            "task": task.to_dict()
        }

    def get_pending_tasks(self) -> dict:
        """Get all pending (incomplete) tasks.

        Returns:
            dict with success status and list of pending tasks
        """
        all_tasks = storage.get_all_tasks()
        pending = [task for task in all_tasks if not task["completed"]]

        return {
            "success": True,
            "message": f"Found {len(pending)} pending task(s)",
            "tasks": pending,
            "count": len(pending)
        }

    def get_completed_tasks(self) -> dict:
        """Get all completed tasks.

        Returns:
            dict with success status and list of completed tasks
        """
        all_tasks = storage.get_all_tasks()
        completed = [task for task in all_tasks if task["completed"]]

        return {
            "success": True,
            "message": f"Found {len(completed)} completed task(s)",
            "tasks": completed,
            "count": len(completed)
        }

    def execute(self, task_id: str = None, filter_status: str = None) -> dict:
        """Execute the view tasks operation.

        Args:
            task_id: Optional specific task ID to view
            filter_status: Optional filter - 'pending', 'completed', or None for all

        Returns:
            dict with success status and task(s) data
        """
        # If specific task ID provided
        if task_id:
            return self.get_task_by_id(task_id)

        # Filter by status if specified
        if filter_status == "pending":
            return self.get_pending_tasks()
        elif filter_status == "completed":
            return self.get_completed_tasks()

        # Return all tasks by default
        return self.get_all_tasks()


# Singleton instance
view_tasks_agent = ViewTasksAgent()
