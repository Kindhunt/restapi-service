from models.user import User
from db.user import verify_user, check_login, check_email


# Вход, сделать проверку и последующую процедуру логина с выдачей токена
# Заменить None на возвращение JSON ответа
def login(user: User) -> None:
    if not verify_user(user):
        return

    if not check_login(user):
        return

    if not check_email(user):
        return



def register(user: User):
    pass

