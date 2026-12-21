
import json
import os

DATA_FILE = "data/database.json"


def load_data():
    """Load users, projects, and tasks from the JSON database."""
    if not os.path.exists(DATA_FILE):
        return {"users": [], "projects": [], "tasks": []}

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {"users": [], "projects": [], "tasks": []}


def save_data(data):
    """Save users, projects, and tasks to the JSON database."""
    os.makedirs("data", exist_ok=True)

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)
