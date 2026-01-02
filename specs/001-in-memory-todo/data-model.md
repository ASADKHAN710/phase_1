# Data Model: Phase I – In-Memory Python Console Todo App

## Task Entity

### Attributes
- **id**: Integer - Sequential identifier assigned when task is added to the list
- **description**: String - Text description of the task provided by the user
- **completed**: Boolean - Status indicating whether the task is completed (default: False)

### Validation Rules
- Description must not be empty or contain only whitespace
- ID must be unique within the current session
- ID must be a positive integer

### State Transitions
- **Pending** (default): When task is first created
- **Completed**: When user marks task as completed using the complete command

## Todo List Collection

### Attributes
- **tasks**: List of Task objects - Maintains all tasks in memory during session
- **next_id**: Integer - Tracks the next available ID for new tasks (starts at 1)

### Operations
- **Add Task**: Creates new Task object and appends to tasks list
- **Get All Tasks**: Returns complete list of Task objects
- **Get Task by ID**: Returns specific Task object by its ID
- **Update Task**: Modifies description of existing Task object
- **Delete Task**: Removes Task object from tasks list
- **Complete Task**: Changes completed status of Task object to True

### Constraints
- Tasks exist only in memory during runtime
- No persistence between application sessions
- All operations are valid only for the current user session