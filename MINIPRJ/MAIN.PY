from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
tasks_db = [
    {
        "id": 1,
        "title": "Thiet ke database Shop AI",
        "description": "Xay dung bang",
        "assignee": "QuyDev",
        "priority": 1,
        "status": "todo",
        "created_at": "2026-07-01"
    },
    {
        "id": 2,
        "title": "Code API",
        "description": "JWT",
        "assignee": "FixerQ",
        "priority": 2,
        "status": "done",
        "created_at": "2026-07-01"
    }
]

class Task(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: str
    assignee: str
    priority: int = Field(..., ge=1, le=5)

class Status(BaseModel):
    status: str

@app.get("/tasks")
def get_tasks(status: str = ""):
    if status:
        return [i for i in tasks_db if i["status"] == status]
    return tasks_db

@app.post("/tasks")
def create(task: Task):
    for i in tasks_db:
        if i["title"] == task.title:
            raise HTTPException(400, "Title already exists")

    new = {
        "id": len(tasks_db) + 1,
        **task.model_dump(),
        "status": "todo",
        "created_at": "2026-07-04"
    }
    tasks_db.append(new)
    return new

@app.put("/tasks/{id}")
def update(id: int, s: Status):
    for i in tasks_db:
        if i["id"] == id:
            if i["status"] == "done":
                raise HTTPException(400, "Task already done")
            i["status"] = s.status
            return i
    raise HTTPException(404, "Task not found")

@app.delete("/tasks/{id}")
def delete(id: int):
    for i, t in enumerate(tasks_db):
        if t["id"] == id:
            tasks_db.pop(i)
            return {"message": "Deleted"}
    raise HTTPException(404, "Task not found")

def calculate_team_metrics():
    total = len(tasks_db)
    done = len([i for i in tasks_db if i["status"] == "done"])
    rate = 0 if total == 0 else done / total * 100
    return total, done, rate

@app.get("/tasks/analytics/dashboard")
def dashboard():
    total, done, rate = calculate_team_metrics()
    return {
        "total_tasks": total,
        "completed_tasks": done,
        "completion_rate": rate
    }