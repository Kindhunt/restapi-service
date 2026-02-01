from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class User(BaseModel):
    id: UUID
    login: str
    email: EmailStr
    password: str | None = Field(min_length=8,max_length=128)

