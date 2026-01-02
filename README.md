# Phase I – In-Memory Python Console Todo App

A simple, in-memory console-based todo application implemented in Python as part of the AI-Native Todo Application project.

## Features

- Add new tasks
- View all tasks
- Update existing tasks
- Delete tasks
- Mark tasks as completed

## Requirements

- Python 3.13+

## Usage

Run the application:
```bash
python -m src.todo_app.main
```

Then use the following commands:
- `add "task description"` - Add a new task
- `view` - View all tasks
- `update <id> "new description"` - Update a task
- `delete <id>` - Delete a task
- `complete <id>` - Mark a task as completed
- `help` - Show available commands
- `quit` - Exit the application

## Example Session

```
$ python -m src.todo_app.main
Todo App Started
Type 'help' for available commands or 'quit' to exit.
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
> update 2 "Walk the cat"
Task 2 updated successfully
> view
1. [x] Buy groceries
2. [ ] Walk the cat
> delete 2
Task 2 deleted successfully
> view
1. [x] Buy groceries
> quit
Goodbye!
```