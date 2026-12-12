from contextlib import suppress
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import registry

from config import config

register = registry()

engine = create_async_engine(
    config.database.url,
    echo=False,
    pool_size=10,
    max_overflow=10,
    pool_recycle=600,
    pool_pre_ping=True,
    pool_timeout=40,
)

async_session_maker = async_sessionmaker[AsyncSession](
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            with suppress(Exception):
                await session.rollback()
            raise
        finally:
            await session.close()