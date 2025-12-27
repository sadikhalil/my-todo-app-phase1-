"""Delete Task Agent - Handles deleting tasks from the todo list."""

from app import storage


class DeleteTaskAgent:
    """Agent responsible for deleting tasks.

    Responsibilities:
    - Verify task exists before deletion
    - Provide confirmation request before deletion
    - Execute deletion after confirmation
    - Return confirmation that the task was deleted

    Limitations:
    - Must not modify task content
    - Must not add or list tasks
    """

    def __init__(self):
        self.name = "DeleteTaskAgent"

    def get_task_for_confirmation(self, task_id: str) -> dict:
        """Get task details for deletion confirmation.

        Args:
            task_id: The ID of the task to delete

        Returns:
            dict with task details or error if not found
        """
        task = storage.get_task(task_id)
        if not task:
            return {
                "success": False,
                "message": "Task not found",
                "requires_confirmation": False
            }

        return {
            "success": True,
            "message": f"Are you sure you want to delete '{task.title}'?",
            "requires_confirmation": True,
            "task": task.to_dict()
        }

    def execute(self, task_id: str, confirmed: bool = False) -> dict:
        """Execute the delete task operation.

        Args:
            task_id: The ID of the task to delete
            confirmed: Whether deletion has been confirmed by user

        Returns:
            dict with success status and message
        """
        # Check if task exists
        task = storage.get_task(task_id)
        if not task:
            return {
                "success": False,
                "message": "Task not found. It may have already been deleted."
            }

        # If not confirmed, return confirmation request
        if not confirmed:
            return self.get_task_for_confirmation(task_id)

        # Store task title before deletion for message
        task_title = task.title

        # Execute deletion
        deleted = storage.delete_task(task_id)

        if deleted:
            return {
                "success": True,
                "message": f"Task '{task_title}' has been deleted successfully!"
            }
        else:
            return {
                "success": False,
                "message": "Failed to delete task. Please try again."
            }


# Singleton instance
delete_task_agent = DeleteTaskAgent()
