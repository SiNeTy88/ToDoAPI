from fastapi import APIRouter
from schemas.tasks import Task
import crud.tasks as tasks

router = APIRouter(
    prefix="/tasks",         
    tags=["Tasks"] 
)

@router.post("/")
async def add_tasks(task: Task):
    return tasks.add_tasks(task)

@router.get("/")
async def get_tasks():
    return tasks.get_tasks()


@router.delete("/{task_id}")
async def delete_task(task_id: int):
    return tasks.delete_task(task_id)