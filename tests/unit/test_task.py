"""
Unit tests for the Task model.
"""
import pytest
from src.todo_app.models.task import Task


def test_task_creation():
    """Test creating a valid task."""
    task = Task(id=1, description="Test task", completed=False)
    assert task.id == 1
    assert task.description == "Test task"
    assert task.completed is False


def test_task_creation_default_completed():
    """Test creating a task with default completed status."""
    task = Task(id=1, description="Test task")
    assert task.completed is False


def test_task_creation_empty_description():
    """Test creating a task with empty description raises ValueError."""
    with pytest.raises(ValueError, match="Task description cannot be empty"):
        Task(id=1, description="")


def test_task_creation_whitespace_description():
    """Test creating a task with whitespace-only description raises ValueError."""
    with pytest.raises(ValueError, match="Task description cannot be empty"):
        Task(id=1, description="   ")


def test_task_creation_negative_id():
    """Test creating a task with negative ID raises ValueError."""
    with pytest.raises(ValueError, match="Task ID must be a positive integer"):
        Task(id=-1, description="Test task")


def test_task_creation_zero_id():
    """Test creating a task with zero ID raises ValueError."""
    with pytest.raises(ValueError, match="Task ID must be a positive integer"):
        Task(id=0, description="Test task")