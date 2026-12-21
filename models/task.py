
class Task:
    """Represent a task that can have multiple contributors."""

    task_count = 0

    def __init__(self, title, task_id, assigned_to=None):
        """Initialize a task with a title, ID, and contributors."""
        self.title = title
        self.task_id = task_id
        self.status = "Pending"
        self.assigned_to = assigned_to or []
        Task.task_count += 1

    @property
    def is_complete(self):
        """Check whether the task is complete."""
        return self.status == "Complete"

    def mark_complete(self):
        """Mark the task as complete."""
        self.status = "Complete"

    def add_contributor(self, user):
        """Add a user as a contributor if not already assigned."""
        if user not in self.assigned_to:
            self.assigned_to.append(user)

    def __str__(self):
        """Return a readable summary of the task."""
        return f"{self.title} - {self.status}"

