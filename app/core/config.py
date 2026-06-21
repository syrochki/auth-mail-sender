import os

import secrets

from pydantic_core import MultiHostUrl
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import (
    computed_field,
    EmailStr,
    PostgresDsn,
    NatsDsn,
)


class Settings(BaseSettings):

    # api

    APP_NAME: str = ""
    DOMAIN: str = ""

    # security

    ACCESS_TOKEN_EXPIRE_SECONDS: int = 30 * 60
    SECRET_KEY: str = secrets.token_urlsafe(32)
    ALGORITHM: str = "HS256"

    # frontend

    FRONTEND_HOST: str = "http://localhost:3000"

    # aiosmtp service

    EMAILS_FROM_EMAIL: EmailStr = "mailtestapp@mail.com"
    EMAILS_FROM_NAME: EmailStr = "mailtestapp@mail.com"
    SMTP_TLS: bool = True
    SMTP_SSL: bool = False
    SMTP_PORT: int = 587
    SMTP_HOST: str = ""
    SMTP_USER: str = "admin@example.com"
    SMTP_PASSWORD: str = secrets.token_urlsafe(16)

    # nats

    NATS_HOST: str = ""
    NATS_PORT: int = 4222

    @computed_field  # type: ignore[prop-decorator]
    @property
    def NATS_URL(self) -> str:
        multihosturl = MultiHostUrl.build(
            scheme="nats",
            host=self.NATS_HOST,
            port=self.NATS_PORT,
        )

        return str(NatsDsn(multihosturl))

    # postgres

    POSTGRES_USER: str = ""
    POSTGRES_DB: str = ""
    POSTGRES_PASSWORD: str = ""
    POSTGRES_HOST: str = ""
    POSTGRES_PORT: int = 5432

    @computed_field  # type: ignore[prop-decorator]
    @property
    def POSTGRES_URL(self) -> str:
        multihosturl = MultiHostUrl.build(
            scheme="postgresql+asyncpg",
            username=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            host=self.POSTGRES_HOST,
            port=self.POSTGRES_PORT,
            path=self.POSTGRES_DB,
        )

        return str(PostgresDsn(multihosturl))

    model_config = SettingsConfigDict(
        env_file=os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "../..", ".env"
        )
    )


settings = Settings()
database_url = settings.POSTGRES_URL
