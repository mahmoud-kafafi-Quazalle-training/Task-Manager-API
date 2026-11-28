from fastapi import FastAPI

from app.controllers.task_controller import TaskController
from app.exception_handlers import register_exception_handlers
from app.repositories.task_repository import InMemoryTaskRepository
from app.routers.task_router import create_task_router
from app.services.task_service import TaskService


def create_app() -> FastAPI:
    app = FastAPI(title="Task Manager API")
    repository = InMemoryTaskRepository()
    service = TaskService(repository)
    controller = TaskController(service)
    register_exception_handlers(app)
    app.include_router(create_task_router(controller))
    return app


app = create_app()
