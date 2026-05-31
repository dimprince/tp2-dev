from fastapi import FastAPI #HTTPException
from pydantic import BaseModel

app = FastAPI()
class Task(BaseModel):
    id: int
    nom: str
    description: str
    completed: bool
tasks = []
@app.get ("/") # methode GET de HTTP
async def root():
    return{"message":"Bienvenue dans la Gestion des taches"}
@app.get ("/tasks")
async def get_tasks():
    return tasks
@app.post("/tasks") #method POST de HTTP
async def add_task(task: Task):
    for t in tasks:
        if t.id == task.id:
            raise HTTPException(status_code=400, detail="Une tâche avec cet ID existe déjà")
    tasks.append(task)
    return {"message": "Tâche ajoutée avec succès", "task": task}
@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Tâche non trouvée")
@app.get("/tasks/search/{keyword}")
def search_task(keyword: str):
    result = [
        task for task in tasks
        if keyword.lower() in task.description.lower()
    ]
    return result
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Tâche supprimée avec succès"}
    raise HTTPException(status_code=404, detail="Tâche non trouvée")

""" from task_manager import TaskManager


def show_menu():
    print("\n===== Gestionnaire de tâches - Python =====")
    print("1. Ajouter une tâche")
    print("2. Afficher toutes les tâches")
    print("3. Marquer une tâche comme terminée")
    print("4. Supprimer une tâche")
    print("5. Rechercher une tâche")
    print("0. Quitter")


def read_int(message: str) -> int:
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Veuillez entrer un nombre valide.")


def display_tasks(tasks):
    if not tasks:
        print("Aucune tâche à afficher.")
        return
    for task in tasks:
        print(task)


def main():
    manager = TaskManager()

    while True:
        show_menu()
        choice = read_int("Votre choix : ")

        if choice == 1:
            description = input("Description : ")
            manager.add_task(description)
            print("Tâche ajoutée.")
        elif choice == 2:
            display_tasks(manager.get_all_tasks())
        elif choice == 3:
            task_id = read_int("ID de la tâche à terminer : ")
            success = manager.mark_task_as_completed(task_id)
            print("Tâche terminée." if success else "Tâche introuvable.")
        elif choice == 4:
            task_id = read_int("ID de la tâche à supprimer : ")
            success = manager.delete_task(task_id)
            print("Tâche supprimée." if success else "Tâche introuvable.")
        elif choice == 5:
            keyword = input("Mot-clé : ")
            display_tasks(manager.search_tasks(keyword))
        elif choice == 0:
            print("Fin du programme.")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main() """
