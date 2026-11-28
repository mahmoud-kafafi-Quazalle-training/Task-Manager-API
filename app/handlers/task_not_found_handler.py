from fastapi import Request
from fastapi.responses import JSONResponse

from app.exceptions import TaskNotFoundError


async def task_not_found_handler(
    _request: Request, _error: TaskNotFoundError
) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": "Task not found"})
