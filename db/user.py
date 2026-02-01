from typing import List
from uuid import UUID

from pydantic import EmailStr
from sqlalchemy import insert, delete, update

from dbapi import engine
from models.user import User
from logic.security import verify_password
from tables import tasks, users


def get_users_by_mail(email: EmailStr) -> List[User]:
    arr: List[User] = []

    with engine.connect() as connection:
        stmt = tasks.select().where(tasks.c.email == email)
        result = connection.execute(stmt)

        for row in result:
            arr.append(
                User(id=row.id,
                     login=row.login,
                     email=row.email,
                     password=None)
            )

    return arr


def add_user(user: User) -> None:
    with engine.connect() as connection:
        stmt = insert(users).values({
            "login": user.login,
            "email": user.email,
            "password": user.password,
        })
        connection.execute(stmt)

def remove_user(user: User) -> None:
    with engine.connect() as connection:
        stmt = delete(tasks).where(tasks.c.user_id == user.id)
        stmt_2 = delete(users).where(users.c.id == user.id)

        connection.execute(stmt)
        connection.execute(stmt_2)

def edit_user(user_id: UUID, new_user: User) -> None:
    with (engine.connect() as connection):
        stmt = update(users)\
            .where(users.c.id == user_id)\
            .values(email=new_user.email)
        connection.execute(stmt)

def verify_user(user: User) -> bool:
    with engine.connect() as connection:
        stmt = users.select().where(users.c.login == user.login)
        result = connection.execute(stmt)
        for row in result:
            if row:
                return verify_password(user.password, row.password)
    return False

def check_login(user: User) -> bool:
    with engine.connect() as connection:
        stmt = users.select().where(users.c.login == user.login)
        result = connection.execute(stmt)
        for row in result:
            if row:
                return False
    return True

def check_email(user: User) -> bool:
    with engine.connect() as connection:
        stmt = users.select().where(users.c.email == user.email)
        result = connection.execute(stmt)
        for row in result:
            if row:
                return False
    return True