# Python Project Management CLI Tool

## Description
A Python command-line application for managing users, projects, and tasks. It allows users to create projects, assign tasks, and track progress.

## Features
- Add and list users.
- Create and view projects.
- Add and assign tasks.
- Mark tasks as complete.
- Store data using JSON.

## Technologies
Python, OOP, Argparse, JSON, Rich, and Pytest.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py add-user --name "Arnold" --email "arnold@example.com"
python main.py list-users
python main.py list-projects
python main.py list-tasks
python main.py complete-task --task-id 1
```

## Testing

```bash
pytest -v
```

## Author
Arnold Nyakego Muita
