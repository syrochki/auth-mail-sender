from fastapi import APIRouter, Depends

from app.users.auth import auth_backend
from app.users.schemas import UserCreate, UserRead
from app.users.deps import fastapi_users


router = APIRouter(tags=["auth"], prefix="/auth")


# Регистрация

router.include_router(fastapi_users.get_register_router(UserRead, UserCreate))

# Логин / логаут из системы

router.include_router(fastapi_users.get_auth_router(auth_backend), prefix="/jwt")

# Верификация

router.include_router(fastapi_users.get_verify_router(UserRead))

# Сброс пароля

router.include_router(fastapi_users.get_reset_password_router())
