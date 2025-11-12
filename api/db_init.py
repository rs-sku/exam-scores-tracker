from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from api.settings import Settings

engine = create_async_engine(
    f"postgresql+asyncpg://{Settings.POSTGRES_USER}:{Settings.POSTGRES_PASSWORD}@{Settings.POSTGRES_HOST}:"
    f"{Settings.POSTGRES_PORT}/{Settings.POSTGRES_DB}",
)
DbSession = async_sessionmaker(engine, expire_on_commit=False)
