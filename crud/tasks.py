import json
from schemas.tasks import Task
from fastapi import HTTPException

FILE_PATH = "tasks.json"


def load_task():
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            return [Task(**t) for t in data]
    except FileNotFoundError:
        return []
    
def save_task(tasks):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        return json.dump([t.dict() for t in tasks], f)
    

def get_tasks():
    return load_task()

def add_tasks(task: Task):
    tasks = load_task()
    if any(t.id == task.id for t in tasks):
        raise HTTPException(status_code = 400, detail = "ID вже використовується")
    tasks.append(task)
    save_task(tasks)
    return task

def delete_task(task_id: int):
    tasks = load_task()
    new_tasks = [t for t in tasks if t.id != task_id]
    if len(tasks) == len(new_tasks):
        raise HTTPException(status_code = 404, detail = "Завдання не знайдено.")
    save_task(new_tasks)
    return {"massage": "Виконано."}