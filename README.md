# Python Project Management CLI Tool

## Description
A Python CLI application for managing users, projects, and tasks.

## Features
- Add and list users.
- Create, edit, and list projects.
- Add tasks and multiple contributors.
- Mark tasks as complete.
- Save data using JSON.

## Technologies
Python, OOP, Argparse, Rich, JSON, and Pytest.

## Installation

```bash
git clone git@github.com:Nyakego10/python-project-management-cli.git
cd python-project-management-cli
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
python main.py edit-task --task-id 2 --title "Complete website footer"

```bash
python main.py --help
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

## Data Storage
Data is stored in `data/database.json`.

## Known Limitations
Tasks and projects cannot currently be deleted.

## Author
Arnold Nyakego Muita
