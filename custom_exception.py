from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

# 1. Custom Exception
class TaskNotFound(Exception):
    def __init__(self, task_id):
        self.task_id = task_id


# 2. Exception Handler
@app.exception_handler(TaskNotFound)
async def task_not_found_handler(request: Request, exc: TaskNotFound):
    return JSONResponse(
        status_code=404,
        content={
            "message": "Task not found",
            "task_id": exc.task_id
        }
    )


# 3. Tasks Data
tasks = {
    1: "Learn Python",
    2: "Learn FastAPI",
    3: "Learn PostgreSQL"
}


# 4. Endpoint
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    if task_id not in tasks:
        raise TaskNotFound(task_id)

    return {
        "task_id": task_id,
        "task": tasks[task_id]
    }