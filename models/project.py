
class Project:
    project_count = 0

    def __init__(self, title, description, due_date, project_id):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.project_id = project_id
        self.tasks = []
        Project.project_count += 1

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        if not value:
            raise ValueError("Due date cannot be empty.")
        self._due_date = value

    def add_task(self, task):
        self.tasks.append(task)

    @property
    def task_count(self):
        return len(self.tasks)

    @classmethod
    def create_project(cls, title, description, due_date, project_id):
        return cls(title, description, due_date, project_id)

    def __str__(self):
        return f"{self.title} | Due: {self.due_date} | Tasks: {len(self.tasks)}"
