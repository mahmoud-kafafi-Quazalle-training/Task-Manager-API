from fastapi import APIRouter, status

from app.controllers.task_controller import TaskController
from app.schemas.task_schema import DeleteTaskResponse, TaskResponse


def create_task_router(controller: TaskController) -> APIRouter:
    router = APIRouter(prefix="/tasks", tags=["Tasks"])

    # Each route connects an HTTP method and path to a controller function.
    router.add_api_route(
        "", controller.create_task, methods=["POST"],
        response_model=TaskResponse, status_code=status.HTTP_201_CREATED,
    )
    router.add_api_route(
        "", controller.list_tasks, methods=["GET"], response_model=list[TaskResponse],
    )
    router.add_api_route(
        "/{task_id}", controller.get_task, methods=["GET"], response_model=TaskResponse,
    )
    router.add_api_route(
        "/{task_id}", controller.update_task, methods=["PATCH"],
        response_model=TaskResponse,
    )
    router.add_api_route(
        "/{task_id}", controller.delete_task, methods=["DELETE"],
        response_model=DeleteTaskResponse,
    )
    return router
