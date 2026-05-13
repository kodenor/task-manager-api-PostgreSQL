from fastapi import FastAPI, HTTPException, status
from schemas import TaskCreate, TaskUpdate, TaskPatch
from storage import (
    tasks,
    get_tasks_from_storage,
    create_task_in_storage,
    get_task_from_storage,
    update_task_in_storage,
    delete_task_in_storage,
    patch_task_in_storage,
)

app = FastAPI()
current_id = 0


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    return create_task_in_storage(task)


@app.get("/tasks")
def get_tasks(done: bool = None, q: str = None):
    return get_tasks_from_storage(done, q)


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = get_task_from_storage(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    deleted_task = delete_task_in_storage(task_id)
    if not deleted_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "deleted", "task": deleted_task}


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    updated = update_task_in_storage(task_id, task)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated


@app.patch("/tasks/{task_id}")
def patch_task(task_id: int, task: TaskPatch):
    stored_task = patch_task_in_storage(task_id, task)
    if not stored_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return stored_task
