class Task:
    def __init__(self, task_id: int, description: str):
        self.id = task_id
        self.description = description
        self.completed = False

    def mark_as_completed(self):
        self.completed = True

    def __str__(self):
        status = "Terminée" if self.completed else "En cours"
        return f"{self.id}. [{status}] {self.description}"
