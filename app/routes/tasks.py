from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.task import Task, TaskCreate, TaskUpdate

router = APIRouter()

tasks: List[Task] = []
task_id_counter = 1


@router.get("/tasks", response_model=List[Task])
def get_tasks():
    return tasks


@router.post("/tasks", response_model=Task)
def create_task(task: TaskCreate):
    global task_id_counter

    new_task = Task(
        id=task_id_counter,
        title=task.title,
        completed=task.completed
    )

    task_id_counter += 1
    tasks.append(new_task)
    return new_task


@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, task in enumerate(tasks):
        if task.id == task_id:
            tasks.pop(i)
            return {"message": "Task deleted"}

    raise HTTPException(status_code=404, detail="Task not found")

@router.put("/tasks/{task_id}", response_model=Task)
def replace_task(task_id: int, new_task: TaskCreate):
    for task in tasks:
        if task.id == task_id:
            task.title = new_task.title
            task.completed = new_task.completed
            return task

    raise HTTPException(status_code=404, detail="Task not found")


@router.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task_update: TaskUpdate):
    for task in tasks:
        if task.id == task_id:
            if task_update.title is not None:
                task.title = task_update.title
            if task_update.completed is not None:
                task.completed = task_update.completed
            return task

    raise HTTPException(status_code=404, detail="Task not found")
