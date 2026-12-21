
from models.person import Person


class User(Person):
    """Represent a user who can manage multiple projects."""

    def __init__(self, name, email, user_id):
        """Initialize a user and their project list."""
        super().__init__(name, email)
        self.user_id = user_id
        self.projects = []

    def add_project(self, project):
        """Add a project to the user's project list."""
        self.projects.append(project)

    @property
    def project_count(self):
        """Return the number of projects owned by the user."""
        return len(self.projects)

    def __str__(self):
        """Return a readable representation of the user."""
        return f"User: {self.name} | Email: {self.email}"
