# services/task_service.py
from uuid import UUID
from typing import Dict, List
from fastapi import HTTPException
from models.task import Task, TaskStatus
from schemas.task import TaskCreate, TaskUpdate, TaskResponse, PaginatedTasksResponse, TaskFilter

class TaskService:
    _tasks_db: Dict[UUID, Task] = {}

    def __init__(self):
        self.tasks = TaskService._tasks_db

    async def create_task(self, user_id: UUID, task_data: TaskCreate) -> TaskResponse:
        new_task = Task(**task_data.model_dump(), user_id=user_id)
        self.tasks[new_task.id] = new_task
        return TaskResponse.model_validate(new_task)

    async def get_task(self, user_id: UUID, task_id: UUID) -> TaskResponse:
        task = self.tasks.get(task_id)
        if not task or task.user_id != user_id:
            raise HTTPException(status_code=404, detail="Task not found")
        return TaskResponse.model_validate(task)

    async def update_task(self, user_id: UUID, task_id: UUID, update_data: TaskUpdate) -> TaskResponse:
        task = self.tasks.get(task_id)
        if not task or task.user_id != user_id:
            raise HTTPException(status_code=404, detail="Task not found")
        
        # Only update fields that are not None
        update_dict = update_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(task, key, value)
        return TaskResponse.model_validate(task)

    async def delete_task(self, user_id: UUID, task_id: UUID):
        task = self.tasks.get(task_id)
        if not task or task.user_id != user_id:
            raise HTTPException(status_code=404, detail="Task not found")
        del self.tasks[task_id]

    async def list_tasks(self, user_id: UUID, filters: TaskFilter, limit: int, offset: int) -> PaginatedTasksResponse:
        # 1. Get all tasks owned by this user
        user_tasks = [t for t in self.tasks.values() if t.user_id == user_id]

        # 2. Apply filters
        if filters.status:
            user_tasks = [t for t in user_tasks if t.status == filters.status]
        if filters.search:
            user_tasks = [t for t in user_tasks if filters.search.lower() in t.title.lower()]

        # 3. Pagination
        total = len(user_tasks)
        paginated_items = user_tasks[offset : offset + limit]
        
        return PaginatedTasksResponse(items=paginated_items, total=total, limit=limit, offset=offset)

    async def complete_task(self, user_id: UUID, task_id: UUID) -> TaskResponse:
        task = self.tasks.get(task_id)
        if not task or task.user_id != user_id:
            raise HTTPException(status_code=404, detail="Task not found")
        
        if task.status == TaskStatus.COMPLETED:
            raise HTTPException(status_code=400, detail="Already completed")
            
        task.status = TaskStatus.COMPLETED
        return TaskResponse.model_validate(task)

def get_task_service() -> TaskService:
    return TaskService()