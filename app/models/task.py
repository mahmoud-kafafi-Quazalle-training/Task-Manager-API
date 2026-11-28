from dataclasses import dataclass

from app.constants.task_status import TaskStatus


@dataclass(frozen=True)
class Task:
    id: int
    title: str
    description: str
    status: TaskStatus = TaskStatus.PENDING
