class Task:
    task_count = 0

    def __init__(self, title, task_id, assigned_to=None):
        self.title = title
        self.task_id = task_id
        self.status = "Pending"
        self.assigned_to = assigned_to or []
        Task.task_count += 1

    @property
    def is_complete(self):
        return self.status == "Complete"

    def mark_complete(self):
        self.status = "Complete"

    def add_contributor(self, user):
        if user not in self.assigned_to:
            self.assigned_to.append(user)

    def __str__(self):
        return f"{self.title} - {self.status}"
