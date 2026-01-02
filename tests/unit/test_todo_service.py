"""
Unit tests for the TodoService.
"""
import pytest
from src.todo_app.services.todo_service import TodoService
from src.todo_app.models.task import Task


def test_add_task():
    """Test adding a task to the service."""
    service = TodoService()
    task = service.add_task("Test task")

    assert task.id == 1
    assert task.description == "Test task"
    assert task.completed is False

    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0] == task


def test_add_task_empty_description():
    """Test adding a task with empty description raises ValueError."""
    service = TodoService()
    with pytest.raises(ValueError, match="Task description cannot be empty"):
        service.add_task("")


def test_add_task_whitespace_description():
    """Test adding a task with whitespace-only description raises ValueError."""
    service = TodoService()
    with pytest.raises(ValueError, match="Task description cannot be empty"):
        service.add_task("   ")


def test_get_all_tasks_empty():
    """Test getting all tasks when list is empty."""
    service = TodoService()
    tasks = service.get_all_tasks()

    assert len(tasks) == 0


def test_get_all_tasks_multiple():
    """Test getting all tasks when multiple tasks exist."""
    service = TodoService()
    service.add_task("Task 1")
    service.add_task("Task 2")

    tasks = service.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[0].description == "Task 1"
    assert tasks[1].id == 2
    assert tasks[1].description == "Task 2"


def test_get_task_by_id():
    """Test getting a specific task by ID."""
    service = TodoService()
    task = service.add_task("Test task")

    found_task = service.get_task_by_id(task.id)
    assert found_task == task
    assert found_task.id == task.id
    assert found_task.description == task.description


def test_get_task_by_id_not_found():
    """Test getting a task by ID that doesn't exist."""
    service = TodoService()
    service.add_task("Test task")

    found_task = service.get_task_by_id(999)
    assert found_task is None


def test_update_task():
    """Test updating an existing task."""
    service = TodoService()
    original_task = service.add_task("Original task")

    result = service.update_task(original_task.id, "Updated task")

    assert result is True
    updated_task = service.get_task_by_id(original_task.id)
    assert updated_task.description == "Updated task"


def test_update_task_not_found():
    """Test updating a task that doesn't exist."""
    service = TodoService()
    service.add_task("Test task")

    result = service.update_task(999, "Updated task")

    assert result is False


def test_update_task_empty_description():
    """Test updating a task with empty description raises ValueError."""
    service = TodoService()
    task = service.add_task("Test task")

    with pytest.raises(ValueError, match="Task description cannot be empty"):
        service.update_task(task.id, "")


def test_update_task_whitespace_description():
    """Test updating a task with whitespace-only description raises ValueError."""
    service = TodoService()
    task = service.add_task("Test task")

    with pytest.raises(ValueError, match="Task description cannot be empty"):
        service.update_task(task.id, "   ")


def test_delete_task():
    """Test deleting an existing task."""
    service = TodoService()
    task = service.add_task("Test task")

    result = service.delete_task(task.id)

    assert result is True
    tasks = service.get_all_tasks()
    assert len(tasks) == 0
    assert service.get_task_by_id(task.id) is None


def test_delete_task_not_found():
    """Test deleting a task that doesn't exist."""
    service = TodoService()
    service.add_task("Test task")

    result = service.delete_task(999)

    assert result is False
    tasks = service.get_all_tasks()
    assert len(tasks) == 1


def test_mark_task_completed():
    """Test marking a task as completed."""
    service = TodoService()
    task = service.add_task("Test task")

    result = service.mark_task_completed(task.id)

    assert result is True
    completed_task = service.get_task_by_id(task.id)
    assert completed_task.completed is True


def test_mark_task_completed_not_found():
    """Test marking a task as completed that doesn't exist."""
    service = TodoService()
    service.add_task("Test task")

    result = service.mark_task_completed(999)

    assert result is False


def test_validate_task_id():
    """Test validating task IDs."""
    service = TodoService()

    # Valid IDs should return True
    assert service.validate_task_id(1) is True
    assert service.validate_task_id(100) is True

    # Invalid IDs should return False
    assert service.validate_task_id(0) is False
    assert service.validate_task_id(-1) is False
    assert service.validate_task_id(-100) is False