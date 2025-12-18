# main.py
from fastapi import FastAPI
from api.v1 import auth_routes, task_routes

app = FastAPI(title="Task Manager API")

app.include_router(auth_routes.router, prefix="/v1")
app.include_router(task_routes.router, prefix="/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the Task Manager API"}