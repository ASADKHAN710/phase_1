# Todo App API Contracts

Since this is a console application, there are no HTTP APIs. However, the following interface contracts define the expected behavior:

## Console Commands Interface

### Add Task
- **Command**: `add "task description"`
- **Input**: Task description string
- **Output**: Success message with assigned ID or error message
- **Validations**: Description must not be empty

### View Tasks
- **Command**: `view`
- **Input**: None
- **Output**: List of all tasks with IDs and completion status
- **Validations**: None

### Update Task
- **Command**: `update <id> "new description"`
- **Input**: Task ID (integer) and new description string
- **Output**: Success message or error message
- **Validations**: ID must exist, description must not be empty

### Delete Task
- **Command**: `delete <id>`
- **Input**: Task ID (integer)
- **Output**: Success message or error message
- **Validations**: ID must exist

### Complete Task
- **Command**: `complete <id>`
- **Input**: Task ID (integer)
- **Output**: Success message or error message
- **Validations**: ID must exist