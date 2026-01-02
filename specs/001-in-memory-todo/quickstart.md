# Quickstart Guide: Phase I – In-Memory Python Console Todo App

## Prerequisites
- Python 3.13 or higher
- UV package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync`
4. Run the application: `python -m src.todo_app.main`

## Usage
1. Run the application to start the console interface
2. Use the following commands:
   - `add "task description"` - Add a new task
   - `view` - View all tasks with their status
   - `update <id> "new description"` - Update an existing task
   - `delete <id>` - Delete a task
   - `complete <id>` - Mark a task as completed
   - `quit` - Exit the application

## Example Workflow
```
$ python -m src.todo_app.main
Todo App Started
> add "Buy groceries"
Task added successfully with ID: 1
> add "Walk the dog"
Task added successfully with ID: 2
> view
1. [ ] Buy groceries
2. [ ] Walk the dog
> complete 1
Task 1 marked as completed
> view
1. [x] Buy groceries
2. [ ] Walk the dog
> quit
Goodbye!
```

## Testing
Run the test suite with: `uv run pytest`