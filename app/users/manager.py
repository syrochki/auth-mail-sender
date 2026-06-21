import uuid

from fastapi import Request, Response
from fastapi_users import BaseUserManager, UUIDIDMixin

from app.users.models import User
from app.events.schemas import EmailSendS
from app.events.brokers.main import broker
from app.core.config import settings

from loguru import logger


class UserManager(UUIDIDMixin, BaseUserManager[User, uuid.UUID]):
    reset_password_token_secret = settings.SECRET_KEY
    verification_token_secret = settings.SECRET_KEY

    async def on_after_register(
        self,
        user: User,
        request: Request | None = None,
    ) -> None:

        # Отправить на email пользователя письмо с предупреждением регистрации
        email_to_user = EmailSendS.model_validate(user)

        await broker.publish(email_to_user.model_dump(), subject="auth_user.register")
        logger.info(
            f"Пользователь {user.id} зарегистрирован, подтверждение регистрации"
        )

        return await super().on_after_register(user, request)

    async def on_after_login(
        self,
        user: User,
        request: Request | None = None,
        response: Response | None = None,
    ) -> None:
        # Отправить пользователю уведомление о входе в систему

        user_data = EmailSendS.model_validate(user)

        await broker.publish(user_data.model_dump(), subject="auth_user.login")
        logger.info(
            f"Пользователь {user.id} авторизирован, ожидается подтверждение входа"
        )

        return await super().on_after_login(user, request, response)

    async def on_after_request_verify(
        self,
        user: User,
        token: str,
        request: Request | None = None,
    ) -> None:
        # Отправить на email пользователю письмо с подтверждением рег/логина
        logger.info(
            f"Пользователь {user.id} подтверждает учётную запись. Токен верификации: {token}"
        )
        return await super().on_after_request_verify(user, token, request)

    # Сброс пароля

    async def on_after_forgot_password(
        self,
        user: User,
        token: str,
        request: Request | None = None,
    ) -> None:
        # Отправить на email пользователя письмо для сброса пароля
        logger.info(f"Пользователь {user.id} забыл свой пароль. Токен сброса: {token}")
        return await super().on_after_forgot_password(user, token, request)

    async def on_after_reset_password(
        self,
        user: User,
        request: Request | None = None,
    ) -> None:
        # Пользователь успешно сбросил пароль
        logger.info(f"Пользователь {user.id} успешно сбросил пароль")
        return await super().on_after_reset_password(user, request)
