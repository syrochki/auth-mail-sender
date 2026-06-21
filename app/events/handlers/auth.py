from app.core.email.utils import send_email
from app.events.schemas import EmailSendS

from typing import Any


async def after_user_registration(user_data: dict[str, Any]) -> None:

    user = EmailSendS(**user_data)

    await send_email(
        recipient=user.email,
        subject="Это тест регистрации электронной почты на EmailTestAPI!",
        body=f"Привет {user.first_name} {user.last_name}, \nТест твоей регистрации прошёл успешно!\nEmail пользователя: {user.email}",
    )


async def after_user_login(user_data: dict[str, Any]) -> None:

    user = EmailSendS(**user_data)

    await send_email(
        recipient=user.email,
        subject="Это тест авторизации электронной почты на EmailTestAPI!",
        body=f"Привет {user.first_name} {user.last_name}, \nТест твоей авторизации прошёл успешно!\nEmail пользователя: {user.email}",
    )
