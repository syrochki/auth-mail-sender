import uuid

from fastapi import Depends
from fastapi_users.db import SQLAlchemyUserDatabase
from fastapi_users import FastAPIUsers
from fastapi_users.password import PasswordHelper

from pwdlib import PasswordHash, exceptions
from pwdlib.hashers.bcrypt import BcryptHasher

from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.db.sessions import get_session_without_commit
from app.users.models import User
from app.users.manager import UserManager
from app.users.auth import auth_backend

from typing import Any


password_hash = PasswordHash((BcryptHasher(),))

password_helper = PasswordHelper(password_hash)


async def get_user_db(
    session: AsyncSession = Depends(get_session_without_commit),
) -> Any:
    yield SQLAlchemyUserDatabase(session, User)


async def get_user_manager(user_db=Depends(get_user_db)):  # type: ignore
    yield UserManager(user_db, password_helper)


fastapi_users = FastAPIUsers[User, uuid.UUID](
    get_user_manager,
    [auth_backend],
)

current_active_user = fastapi_users.current_user(active=True)

current_superuser = fastapi_users.current_user(superuser=True)
