from task import Task


class TaskManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, description: str):
        # TODO: Valider la description avant d'ajouter la tâche
        task = Task(self.next_id, description)
        self.tasks.append(task)
        self.next_id += 1

    def get_all_tasks(self):
        return self.tasks

    def mark_task_as_completed(self, task_id: int) -> bool:
        # TODO: Utiliser le débogueur pour suivre cette boucle
        for task in self.tasks:
            if task.id == task_id:
                task.mark_as_completed()
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                return True
        return False

    def search_tasks(self, keyword: str):
        return [
            task for task in self.tasks
            if keyword.lower() in task.description.lower()
        ]
