from fastapi import Request
from fastapi.responses import JSONResponse

from app.exceptions import InvalidTitleError


async def invalid_title_handler(
    _request: Request, _error: InvalidTitleError
) -> JSONResponse:
    return JSONResponse(status_code=422, content={"detail": "Title cannot be empty"})
