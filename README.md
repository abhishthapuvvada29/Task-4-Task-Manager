
# Command-Line Task Manager

## About
A simple command-line task manager built using Python.

## Features
- Add tasks
- View all tasks
- Filter tasks by status
- Filter tasks by due date
- Complete tasks
- Delete tasks
- Store tasks using JSON
- Automated testing using pytest

## Technologies Used
- Python 3
- argparse
- JSON
- pytest

## Installation

Install Python 3.

Install pytest:

py -m pip install pytest

## Usage

Add a task:

py task_manager.py add "Learn Python" --due 2026-12-01

View tasks:

py task_manager.py list

Filter pending tasks:

py task_manager.py list --status pending

Filter by due date:

py task_manager.py list --due 2026-12-01

Complete a task:

py task_manager.py complete 1

Delete a task:

py task_manager.py delete 1

## Run Tests

py -m pytest -v

## Author
Your Name
