
class Project:
    """Represent a project containing multiple tasks."""

    project_count = 0

    def __init__(self, title, description, due_date, project_id):
        """Initialize a project and its task list."""
        self.title = title
        self.description = description
        self.due_date = due_date
        self.project_id = project_id
        self.tasks = []
        Project.project_count += 1

    @property
    def due_date(self):
        """Return the project's due date."""
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        """Set the due date and reject empty values."""
        if not value:
            raise ValueError("Due date cannot be empty.")
        self._due_date = value

    def add_task(self, task):
        """Add a task to the project."""
        self.tasks.append(task)

    @property
    def task_count(self):
        """Return the number of tasks in the project."""
        return len(self.tasks)

    @classmethod
    def create_project(cls, title, description, due_date, project_id):
        """Create and return a new project."""
        return cls(title, description, due_date, project_id)

    def __str__(self):
        """Return a readable summary of the project."""
        return f"{self.title} | Due: {self.due_date} | Tasks: {len(self.tasks)}"
