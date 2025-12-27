"""Add Task Agent - Handles adding new tasks to the todo list."""

from app import storage


class AddTaskAgent:
    """Agent responsible for adding new tasks.

    Responsibilities:
    - Extract task title, date, and note from user input
    - Validate that title exists
    - Call the task creation storage function
    - Return confirmation that the task was added

    Limitations:
    - Must not modify existing tasks
    - Must not list or delete tasks
    """

    def __init__(self):
        self.name = "AddTaskAgent"

    def validate_input(self, title: str) -> dict:
        """Validate the task input.

        Args:
            title: The task title to validate

        Returns:
            dict with 'valid' boolean and 'message' string
        """
        if not title or not title.strip():
            return {"valid": False, "message": "Task title cannot be empty"}
        if len(title) > 255:
            return {"valid": False, "message": "Task title cannot exceed 255 characters"}
        return {"valid": True, "message": "Valid input"}

    def execute(self, title: str, date: str = None, note: str = None) -> dict:
        """Execute the add task operation.

        Args:
            title: Task title (required)
            date: Task due date (optional)
            note: Task note/description (optional)

        Returns:
            dict with success status and task data or error message
        """
        # Validate input
        validation = self.validate_input(title)
        if not validation["valid"]:
            return {
                "success": False,
                "message": validation["message"]
            }

        # Add the task to storage
        task = storage.add_task(
            title=title.strip(),
            date=date if date else None,
            note=note if note else None
        )

        return {
            "success": True,
            "message": f"Task '{task.title}' has been added successfully!",
            "task": task.to_dict()
        }


# Singleton instance
add_task_agent = AddTaskAgent()
