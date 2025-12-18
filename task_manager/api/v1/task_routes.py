# api/v1/task_routes.py
from uuid import UUID
from fastapi import APIRouter, Depends, status, Query
from typing import Optional
from schemas.task import TaskCreate, TaskUpdate, TaskResponse, PaginatedTasksResponse, TaskFilter
from services.task_service import TaskService, get_task_service
from services.auth_service import AuthService, get_auth_service
from models.user import User
from api.v1.auth_routes import oauth2_scheme

router = APIRouter(prefix="/tasks", tags=["Tasks"])

# Helper to get current user in task routes
async def get_current_user(token: str = Depends(oauth2_scheme), auth_service: AuthService = Depends(get_auth_service)) -> User:
    return await auth_service.get_current_user(token)

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_data: TaskCreate, 
    user: User = Depends(get_current_user), 
    service: TaskService = Depends(get_task_service)
):
    return await service.create_task(user.id, task_data)

@router.get("/", response_model=PaginatedTasksResponse)
async def list_tasks(
    status: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    limit: int = 10,
    offset: int = 0,
    user: User = Depends(get_current_user),
    service: TaskService = Depends(get_task_service)
):
    filters = TaskFilter(status=status, search=search)
    return await service.list_tasks(user.id, filters, limit, offset)

# ... (For brevity, add other methods: get_task, update_task, delete_task, complete_task using the same pattern)