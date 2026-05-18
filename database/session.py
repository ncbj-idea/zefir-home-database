from typing import AsyncGenerator

from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from database.core.settings import db_settings

SYNC_SQLALCHEMY_DATABASE_URL = (
    f"postgresql+psycopg2://{db_settings.connection_string}?"
    f"options=-csearch_path=etl"
)

ASYNC_SQLALCHEMY_DATABASE_URL = f"postgresql+asyncpg://{db_settings.connection_string}?"
sync_engine = create_engine(SYNC_SQLALCHEMY_DATABASE_URL)
async_engine = create_async_engine(
    ASYNC_SQLALCHEMY_DATABASE_URL,
    connect_args={"server_settings": {"search_path": "etl"}},
)

async_session_maker = sessionmaker(
    async_engine,
    expire_on_commit=False,
    autoflush=False,
    class_=AsyncSession,
)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session


async def get_async_engine() -> AsyncEngine:
    return async_engine
