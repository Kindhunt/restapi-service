from typing import List
from uuid import UUID

from sqlalchemy import insert, delete, update

from dbapi import engine
from models.task import Task, Status
from models.user import UserRead
from tables import tasks, statuses


def get_tasks_by_user(user: UserRead) -> List[Task]:
    arr: List[Task] = []

    with engine.connect() as connection:
        stmt = tasks.select()\
            .join(statuses)\
            .where(tasks.c.user_id == user.id)
        result = connection.execute(stmt)

        for row in result:
            status = Status(id=row.status_id,
                            name=row.name)
            arr.append(
                Task(id=row.id,
                     title=row.title,
                     description=row.description,
                     user=user,
                     status=status)
            )

    return arr


def add_task(task: Task) -> None:
    with engine.connect() as connection:
        stmt = insert(tasks).values({
            "title": task.title,
            "description": task.description,
            "status_id": tasks.status.id,
            "user_id": tasks.user.id
        })
        connection.execute(stmt)

def remove_task(task: Task) -> None:
    with engine.connect() as connection:
        stmt = delete(tasks).where(tasks.c.id == task.id)
        connection.execute(stmt)

def edit_task(task_id: UUID, new_task: Task) -> None:
    with (engine.connect() as connection):
        stmt = update(tasks)\
            .where(tasks.c.id == task_id)\
            .values(title=new_task.title,
                    description=new_task.description,
                    status=new_task.status)
        connection.execute(stmt)

