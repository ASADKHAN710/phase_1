"""
Main console interface for the todo application.
"""
from typing import List
from ..models.task import Task
from ..services.todo_service import TodoService


class ConsoleApp:
    """
    Main console interface for interacting with the todo application.
    """

    def __init__(self):
        """Initialize the console app with a todo service."""
        self.service = TodoService()
        self.running = True

    def run(self):
        """Run the main application loop."""
        print("Todo App Started")
        print("Type 'help' for available commands or 'quit' to exit.")

        while self.running:
            try:
                command_input = input("> ").strip()
                if not command_input:
                    continue

                self.process_command(command_input)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def process_command(self, command_input: str):
        """Process a user command."""
        parts = command_input.split(maxsplit=1)
        command = parts[0].lower()

        if command == "quit":
            self.running = False
            print("Goodbye!")
        elif command == "help":
            self.show_help()
        elif command == "add":
            if len(parts) > 1:
                self.handle_add(parts[1])
            else:
                print("Error: Please provide a task description. Usage: add \"task description\"")
        elif command == "view":
            self.handle_view()
        elif command == "update":
            if len(parts) > 1:
                self.handle_update(parts[1])
            else:
                print("Error: Please provide task ID and new description. Usage: update <id> \"new description\"")
        elif command == "delete":
            if len(parts) > 1:
                self.handle_delete(parts[1])
            else:
                print("Error: Please provide task ID. Usage: delete <id>")
        elif command == "complete":
            if len(parts) > 1:
                self.handle_complete(parts[1])
            else:
                print("Error: Please provide task ID. Usage: complete <id>")
        else:
            print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")

    def handle_add(self, description: str):
        """Handle the add command."""
        try:
            # Remove surrounding quotes if present
            if (description.startswith('"') and description.endswith('"')) or \
               (description.startswith("'") and description.endswith("'")):
                description = description[1:-1]

            task = self.service.add_task(description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view(self):
        """Handle the view command."""
        tasks = self.service.get_all_tasks()

        if not tasks:
            print("No tasks in the list.")
            return

        for task in tasks:
            status = "[x]" if task.completed else "[ ]"
            print(f"{task.id}. {status} {task.description}")

    def handle_update(self, args_str: str):
        """Handle the update command."""
        try:
            # Parse the arguments: <id> "new description"
            parts = args_str.split(maxsplit=1)
            if len(parts) < 2:
                print("Error: Please provide both task ID and new description. Usage: update <id> \"new description\"")
                return

            task_id_str, description = parts[0], parts[1]

            # Remove surrounding quotes if present from description
            if (description.startswith('"') and description.endswith('"')) or \
               (description.startswith("'") and description.endswith("'")):
                description = description[1:-1]

            # Validate task ID
            try:
                task_id = int(task_id_str)
            except ValueError:
                print(f"Error: Task ID must be a number, got '{task_id_str}'")
                return

            if task_id <= 0:
                print(f"Error: Task ID must be a positive number, got {task_id}")
                return

            # Attempt to update the task
            success = self.service.update_task(task_id, description)

            if success:
                print(f"Task {task_id} updated successfully")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete(self, args_str: str):
        """Handle the delete command."""
        try:
            # Validate task ID
            try:
                task_id = int(args_str)
            except ValueError:
                print(f"Error: Task ID must be a number, got '{args_str}'")
                return

            if task_id <= 0:
                print(f"Error: Task ID must be a positive number, got {task_id}")
                return

            # Attempt to delete the task
            success = self.service.delete_task(task_id)

            if success:
                print(f"Task {task_id} deleted successfully")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except Exception as e:
            print(f"Error: {e}")

    def handle_complete(self, args_str: str):
        """Handle the complete command."""
        try:
            # Validate task ID
            try:
                task_id = int(args_str)
            except ValueError:
                print(f"Error: Task ID must be a number, got '{args_str}'")
                return

            if task_id <= 0:
                print(f"Error: Task ID must be a positive number, got {task_id}")
                return

            # Attempt to mark task as completed
            success = self.service.mark_task_completed(task_id)

            if success:
                print(f"Task {task_id} marked as completed")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except Exception as e:
            print(f"Error: {e}")

    def show_help(self):
        """Show help information."""
        print("Available commands:")
        print("  add \"task description\"    - Add a new task")
        print("  view                      - View all tasks")
        print("  update <id> \"new description\" - Update a task")
        print("  delete <id>               - Delete a task")
        print("  complete <id>             - Mark a task as completed")
        print("  quit                      - Exit the application")
        print("  help                      - Show this help message")