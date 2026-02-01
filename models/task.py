from uuid import UUID

from pydantic import BaseModel
from models.user import User

class Task(BaseModel):
    id: UUID
    title: str
    description: str
    status: Status
    user: User


class Status(BaseModel):
    id: int
    name: str