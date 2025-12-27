"""Main Agent Handler - Central point for importing and handling all task agents."""

from app.agents.add_task_agent import add_task_agent
from app.agents.delete_task_agent import delete_task_agent
from app.agents.view_tasks_agent import view_tasks_agent
from app.agents.update_task_agent import update_task_agent
from app.agents.mark_complete_agent import mark_complete_agent


class AgentHandler:
    """Central handler for all task agents.

    This class provides a single entry point for all task operations,
    routing requests to the appropriate agent.
    """

    def __init__(self):
        self.add_agent = add_task_agent
        self.delete_agent = delete_task_agent
        self.view_agent = view_tasks_agent
        self.update_agent = update_task_agent
        self.complete_agent = mark_complete_agent

    def add_task(self, title: str, date: str = None, note: str = None) -> dict:
        """Add a new task."""
        return self.add_agent.execute(title, date, note)

    def delete_task(self, task_id: str, confirmed: bool = False) -> dict:
        """Delete a task (requires confirmation)."""
        return self.delete_agent.execute(task_id, confirmed)

    def view_tasks(self, task_id: str = None, filter_status: str = None) -> dict:
        """View all tasks or a specific task."""
        return self.view_agent.execute(task_id, filter_status)

    def update_task(self, task_id: str, title: str = None, date: str = None, note: str = None) -> dict:
        """Update an existing task."""
        return self.update_agent.execute(task_id, title, date, note)

    def mark_complete(self, task_id: str, completed: bool = True) -> dict:
        """Mark a task as complete or incomplete."""
        return self.complete_agent.execute(task_id, completed)

    def toggle_complete(self, task_id: str) -> dict:
        """Toggle task completion status."""
        return self.complete_agent.toggle(task_id)


# Singleton instance
agent_handler = AgentHandler()
