from sqlalchemy.ext.asyncio import (
    AsyncSession,
    AsyncAttrs,
    create_async_engine,
    async_sessionmaker,
)
from sqlalchemy.orm import Mapped, DeclarativeBase, mapped_column
from sqlalchemy import Integer, func, TIMESTAMP
from datetime import datetime

from typing import Annotated

from app.core.config import database_url


async_engine = create_async_engine(database_url)
async_session_maker = async_sessionmaker(async_engine, class_=AsyncSession)

str_uniq = Annotated[str, mapped_column(unique=True, nullable=True)]


class Base(DeclarativeBase, AsyncAttrs):
    __abstract__ = True

    # id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now()
    )
