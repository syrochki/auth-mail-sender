from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.db.database import async_session_maker

from collections.abc import AsyncGenerator


async def get_session_with_commit() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as s:
        try:
            yield s
            await s.commit()
        except Exception:
            await s.rollback()
            raise
        finally:
            await s.close()


async def get_session_without_commit() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as s:
        try:
            yield s
        except Exception:
            await s.rollback()
            raise
        finally:
            await s.close()
