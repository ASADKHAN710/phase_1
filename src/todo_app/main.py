"""
Main entry point for the Todo App.
"""
from .cli.console_app import ConsoleApp


def main():
    """Run the main application."""
    app = ConsoleApp()
    app.run()


if __name__ == "__main__":
    main()