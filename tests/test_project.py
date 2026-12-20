import pytest
from models.user import User
from models.project import Project
from models.task import Task


def test_user_add_project():
    user = User("Arnold", "arnold@example.com", 1)
    project = Project("Portfolio", "My website", "2027-01-30", 1)

    user.add_project(project)

    assert len(user.projects) == 1
    assert user.projects[0].title == "Portfolio"


def test_project_add_task():
    project = Project("Portfolio", "My website", "2027-01-30", 1)
    task = Task("Create homepage", 1)

    project.add_task(task)

    assert len(project.tasks) == 1
    assert project.tasks[0].title == "Create homepage"


def test_task_mark_complete():
    task = Task("Create homepage", 1)

    task.mark_complete()

    assert task.status == "Complete"
    assert task.is_complete is True


def test_task_add_contributor():
    user = User("Arnold", "arnold@example.com", 1)
    task = Task("Create homepage", 1)

    task.add_contributor(user)

    assert len(task.assigned_to) == 1
    assert task.assigned_to[0] == user
def test_project_due_date_setter():
    project = Project("Portfolio", "My website", "2027-01-30", 1)

    project.due_date = "2027-02-15"

    assert project.due_date == "2027-02-15"


def test_project_rejects_empty_due_date():
    project = Project("Portfolio", "My website", "2027-01-30", 1)

    with pytest.raises(ValueError):
        project.due_date = ""
def test_project_due_date_setter():
    project = Project("Portfolio", "My website", "2027-01-30", 1)

    project.due_date = "2027-02-15"

    assert project.due_date == "2027-02-15"


def test_project_rejects_empty_due_date():
    project = Project("Portfolio", "My website", "2027-01-30", 1)

    with pytest.raises(ValueError):
        project.due_date = ""
