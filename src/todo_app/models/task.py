"""
Task data model representing a single todo item.
"""
from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item with an index identifier,
    description text, and completion status.
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty or contain only whitespace")

        if self.id <= 0:
            raise ValueError("Task ID must be a positive integer")

    def validate_description(self, description: str) -> bool:
        """
        Validate a task description.

        Args:
            description: The description to validate

        Returns:
            True if valid, False otherwise
        """
        return bool(description and description.strip())