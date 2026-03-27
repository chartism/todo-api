from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()

DATA_FILE = "data.json"

# Lag fil hvis den ikke finnes
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

# Modell for oppgave
class Task(BaseModel):
    id: int
    title: str
    completed: bool = False

# Hjelpefunksjoner
def read_tasks():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def write_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

# GET - hent alle oppgaver
@app.get("/tasks")
def get_tasks():
    return read_tasks()

# POST - legg til oppgave
@app.post("/tasks")
def add_task(task: Task):
    tasks = read_tasks()
    tasks.append(task.dict())
    write_tasks(tasks)
    return {"message": "Task added"}

# PUT - oppdater oppgave
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    tasks = read_tasks()
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks[i] = updated_task.dict()
            write_tasks(tasks)
            return {"message": "Task updated"}
    return {"error": "Task not found"}

# DELETE - slett oppgave
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    tasks = read_tasks()
    tasks = [task for task in tasks if task["id"] != task_id]
    write_tasks(tasks)
    return {"message": "Task deleted"}