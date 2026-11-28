from fastapi import FastAPI

from app.exceptions import InvalidTitleError, TaskNotFoundError
from app.handlers.invalid_title_handler import invalid_title_handler
from app.handlers.task_not_found_handler import task_not_found_handler


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(TaskNotFoundError, task_not_found_handler)
    app.add_exception_handler(InvalidTitleError, invalid_title_handler)
