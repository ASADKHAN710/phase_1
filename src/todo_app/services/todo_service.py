"""
TodoService with in-memory storage for managing tasks.
"""
from typing import List, Optional
from ..models.task import Task


class TodoService:
    """
    Core business logic for managing tasks in memory.
    """

    def __init__(self):
        """Initialize the service with an empty task list and next ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, description: str) -> Task:
        """
        Create a new task and add it to the list.

        Args:
            description: The task description

        Returns:
            The created Task object

        Raises:
            ValueError: If description is empty or contains only whitespace
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty or contain only whitespace")

        task = Task(id=self._next_id, description=description.strip())
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the list.

        Returns:
            List of all Task objects
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update the description of an existing task.

        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task

        Returns:
            True if the task was updated, False if task ID not found

        Raises:
            ValueError: If new description is empty or contains only whitespace
        """
        if not new_description or not new_description.strip():
            raise ValueError("Task description cannot be empty or contain only whitespace")

        task = self.get_task_by_id(task_id)
        if task:
            task.description = new_description.strip()
            return True
        return False

    def validate_task_id(self, task_id: int) -> bool:
        """
        Validate a task ID.

        Args:
            task_id: The ID to validate

        Returns:
            True if valid, False otherwise
        """
        return task_id > 0

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if task ID not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def mark_task_completed(self, task_id: int) -> bool:
        """
        Mark a task as completed.

        Args:
            task_id: The ID of the task to mark as completed

        Returns:
            True if the task was marked as completed, False if task ID not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False