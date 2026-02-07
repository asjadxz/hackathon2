class Task:
    def __init__(self, title):
        self.title = title        # The name of the task
        self.completed = False    # True if marked complete, False otherwise

    def __str__(self):
        status = "✓" if self.completed else "✗"
        return f"[{status}] {self.title}"
