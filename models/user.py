from models.person import Person


class User(Person):
    def __init__(self, name, email, user_id):
        super().__init__(name, email)
        self.user_id = user_id
        self.projects = []

    def add_project(self, project):
        self.projects.append(project)

    @property
    def project_count(self):
        return len(self.projects)

    def __str__(self):
        return f"User: {self.name} | Email: {self.email}"
