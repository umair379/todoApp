#!/usr/bin/env python3
"""
Todo App - Phase I: In-Memory Console Application

Entry point for the interactive console-based todo manager.
"""

from todo_app.cli.repl import start_repl


def main():
    """Main entry point for the todo application."""
    start_repl()


if __name__ == "__main__":
    main()
