"""
Integration tests for the console flow.
"""
import pytest
from unittest.mock import patch
from io import StringIO
from src.todo_app.cli.console_app import ConsoleApp
from src.todo_app.services.todo_service import TodoService


def test_add_and_view_tasks_integration():
    """Test the complete flow of adding and viewing tasks."""
    app = ConsoleApp()

    # Add a task
    app.handle_add("Buy groceries")
    tasks = app.service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].description == "Buy groceries"
    assert tasks[0].id == 1

    # Add another task
    app.handle_add("Walk the dog")
    tasks = app.service.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[1].description == "Walk the dog"
    assert tasks[1].id == 2

    # View tasks
    # Capture the output of handle_view
    import sys
    from io import StringIO
    captured_output = StringIO()

    # Temporarily redirect stdout to capture print statements
    original_stdout = sys.stdout
    sys.stdout = captured_output
    try:
        app.handle_view()
    finally:
        sys.stdout = original_stdout

    output = captured_output.getvalue()
    assert "1. [ ] Buy groceries" in output
    assert "2. [ ] Walk the dog" in output


def test_task_completion_integration():
    """Test the flow of adding, completing, and viewing tasks."""
    app = ConsoleApp()

    # Add a task
    app.handle_add("Complete project")
    tasks = app.service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].completed is False

    # Mark task as completed
    result = app.service.mark_task_completed(1)
    assert result is True

    # Verify task is completed
    tasks = app.service.get_all_tasks()
    assert tasks[0].completed is True

    # View tasks to confirm completion status
    import sys
    from io import StringIO
    captured_output = StringIO()

    original_stdout = sys.stdout
    sys.stdout = captured_output
    try:
        app.handle_view()
    finally:
        sys.stdout = original_stdout

    output = captured_output.getvalue()
    assert "1. [x] Complete project" in output


def test_update_and_delete_integration():
    """Test the flow of adding, updating, and deleting tasks."""
    app = ConsoleApp()

    # Add a task
    app.handle_add("Original task")
    tasks = app.service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].description == "Original task"

    # Update the task
    import sys
    from io import StringIO
    captured_output = StringIO()
    original_stdout = sys.stdout

    # Capture the update output
    sys.stdout = captured_output
    try:
        app.handle_update("1 \"Updated task\"")
    finally:
        sys.stdout = original_stdout

    output = captured_output.getvalue()
    assert "Task 1 updated successfully" in output

    # Verify the task was updated
    tasks = app.service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].description == "Updated task"

    # Delete the task
    captured_output = StringIO()
    sys.stdout = captured_output
    try:
        app.handle_delete("1")
    finally:
        sys.stdout = original_stdout

    output = captured_output.getvalue()
    assert "Task 1 deleted successfully" in output

    # Verify the task was deleted
    tasks = app.service.get_all_tasks()
    assert len(tasks) == 0