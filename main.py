import argparse
from rich.console import Console
from rich.table import Table
from utils.storage import load_data, save_data
from models.user import User
from models.project import Project
from models.task import Task
console = Console()


def get_next_id(items):
    """Generate the next available ID."""
    if not items:
        return 1
    return max(item["id"] for item in items) + 1


def add_user(args):
    """Add a new user to the database."""
    data = load_data()

    for user in data["users"]:
        if user["email"] == args.email:
            console.print("A user with this email already exists.", style="red")
            return

    new_user = User(args.name, args.email, get_next_id(data["users"]))

    user = {
        "id": new_user.user_id,
        "name": new_user.name,
        "email": new_user.email
    }

    data["users"].append(user)
    save_data(data)
    console.print(f"User {args.name} added successfully!", style="green")


def list_users(args):
    """Display all registered users."""
    data = load_data()

    table = Table(title="Users")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Email")

    for user in data["users"]:
        table.add_row(
            str(user["id"]),
            user["name"],
            user["email"]
        )

    console.print(table)


def add_project(args):
    """Create a project for a user."""
    data = load_data()

    user = next(
        (u for u in data["users"] if u["name"].lower() == args.user.lower()),
        None
    )

    if user is None:
        console.print("User not found. Add the user first.", style="red")
        return

    owner = User(user["name"], user["email"], user["id"])

    new_project = Project.create_project(
        args.title,
        args.description,
        args.due_date,
        get_next_id(data["projects"])
    )

    owner.add_project(new_project)

    project = {
        "id": new_project.project_id,
        "title": new_project.title,
        "description": new_project.description,
        "due_date": new_project.due_date,
        "user_id": owner.user_id
    }

    data["projects"].append(project)
    save_data(data)
    console.print(f"Project {args.title} added successfully!", style="green")


def edit_project(args):
    """Update an existing project."""
    data = load_data()

    project = next(
        (p for p in data["projects"] if p["id"] == args.project_id),
        None
    )

    if project is None:
        console.print("Project not found.", style="red")
        return

    if args.title:
        project["title"] = args.title

    if args.description:
        project["description"] = args.description

    if args.due_date:
        if not args.due_date.strip():
            console.print("Due date cannot be empty.", style="red")
            return
        project["due_date"] = args.due_date

    save_data(data)
    console.print("Project updated successfully!", style="green")


def list_projects(args):
    """Display projects and their owners."""
    data = load_data()

    table = Table(title="Projects")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Owner")
    table.add_column("Due Date")

    for project in data["projects"]:
        user = next(
            (u for u in data["users"] if u["id"] == project["user_id"]),
            None
        )

        if args.user and (
            user is None or user["name"].lower() != args.user.lower()
        ):
            continue

        table.add_row(
            str(project["id"]),
            project["title"],
            user["name"] if user else "Unknown",
            project["due_date"]
        )

    console.print(table)


def add_task(args):
    """Create a task and assign contributors."""
    data = load_data()

    project = next(
        (p for p in data["projects"] if p["title"].lower() == args.project.lower()),
        None
    )

    if project is None:
        console.print("Project not found.", style="red")
        return

    contributors = []
    new_task = Task(args.title, get_next_id(data["tasks"]))

    for name in args.assigned_to or []:
        user = next(
            (u for u in data["users"] if u["name"].lower() == name.lower()),
            None
        )

        if user is None:
            console.print(f"User {name} not found.", style="red")
            return

        contributors.append(user["id"])

        task_user = User(user["name"], user["email"], user["id"])
        new_task.add_contributor(task_user)

    project_object = Project(
        project["title"],
        project["description"],
        project["due_date"],
        project["id"]
    )

    project_object.add_task(new_task)

    task = {
        "id": new_task.task_id,
        "title": new_task.title,
        "status": new_task.status,
        "project_id": project["id"],
        "assigned_to": contributors
    }

    data["tasks"].append(task)
    save_data(data)
    console.print(f"Task {args.title} added successfully!", style="green")


def list_tasks(args):
    """Display tasks and their details."""
    data = load_data()

    table = Table(title="Tasks")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Project")
    table.add_column("Status")
    table.add_column("Contributors")

    for task in data["tasks"]:
        project = next(
            (p for p in data["projects"] if p["id"] == task["project_id"]),
            None
        )

        if args.project and (
            project is None or project["title"].lower() != args.project.lower()
        ):
            continue

        names = [
            u["name"] for u in data["users"]
            if u["id"] in task["assigned_to"]
        ]

        table.add_row(
            str(task["id"]),
            task["title"],
            project["title"] if project else "Unknown",
            task["status"],
            ", ".join(names) or "None"
        )

    console.print(table)

def edit_task(args):
    """Update an existing task."""
    data = load_data()

    task = next(
        (t for t in data["tasks"] if t["id"] == args.task_id),
        None
    )

    if task is None:
        console.print("Task not found.", style="red")
        return

    if args.title:
        task["title"] = args.title

    if args.status:
        task["status"] = args.status

    save_data(data)
    console.print("Task updated successfully!", style="green")

def complete_task(args):
    """Mark a task as complete."""
    data = load_data()

    task = next(
        (t for t in data["tasks"] if t["id"] == args.task_id),
        None
    )

    if task is None:
        console.print("Task not found.", style="red")
        return

    task_object = Task(task["title"], task["id"])
    task_object.mark_complete()

    task["status"] = task_object.status

    save_data(data)
    console.print("Task marked as complete!", style="green")


def main():
    """Set up and run the CLI commands."""
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )

    commands = parser.add_subparsers(dest="command", required=True)

    user_parser = commands.add_parser("add-user")
    user_parser.add_argument("--name", required=True)
    user_parser.add_argument("--email", required=True)
    user_parser.set_defaults(func=add_user)

    commands.add_parser("list-users").set_defaults(func=list_users)

    project_parser = commands.add_parser("add-project")
    project_parser.add_argument("--user", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.add_argument("--description", default="No description")
    project_parser.add_argument("--due-date", default="Not set")
    project_parser.set_defaults(func=add_project)


    edit_project_parser = commands.add_parser("edit-project")
    edit_project_parser.add_argument("--project-id", type=int, required=True)
    edit_project_parser.add_argument("--title")
    edit_project_parser.add_argument("--description")
    edit_project_parser.add_argument("--due-date")
    edit_project_parser.set_defaults(func=edit_project)

    list_project_parser = commands.add_parser("list-projects")
    list_project_parser.add_argument("--user")
    list_project_parser.set_defaults(func=list_projects)

    task_parser = commands.add_parser("add-task")
    task_parser.add_argument("--project", required=True)
    task_parser.add_argument("--title", required=True)
    task_parser.add_argument("--assigned-to", action="append")
    task_parser.set_defaults(func=add_task)

    list_task_parser = commands.add_parser("list-tasks")
    list_task_parser.add_argument("--project")
    list_task_parser.set_defaults(func=list_tasks)

    edit_task_parser = commands.add_parser("edit-task")
    edit_task_parser.add_argument("--task-id", type=int, required=True)
    edit_task_parser.add_argument("--title")
    edit_task_parser.add_argument("--status", choices=["Pending", "Complete"])
    edit_task_parser.set_defaults(func=edit_task)
    complete_parser = commands.add_parser("complete-task")
    complete_parser.add_argument("--task-id", type=int, required=True)
    complete_parser.set_defaults(func=complete_task)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
