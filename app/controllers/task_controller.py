from app.models.task import Task
from app.schemas.task_schema import DeleteTaskResponse, TaskCreate, TaskUpdate
from app.services.task_service import TaskService


class TaskController:
    def __init__(self, service: TaskService) -> None:
        self._service = service

    def create_task(self, data: TaskCreate) -> Task:
        return self._service.create_task(data.title, data.description)

    def list_tasks(self) -> list[Task]:
        return self._service.list_tasks()

    def get_task(self, task_id: int) -> Task:
        return self._service.get_task(task_id)

    def update_task(self, task_id: int, data: TaskUpdate) -> Task:
        return self._service.update_task(
            task_id, data.get("title"), data.get("description"), data.get("status")
        )

    def delete_task(self, task_id: int) -> DeleteTaskResponse:
        self._service.delete_task(task_id)
        return DeleteTaskResponse(message="Task deleted")
