from typing import Annotated, AsyncGenerator

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from api.db_init import DbSession
from api.repo import Repo
from api.service import Service


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with DbSession() as session:
        yield session


def get_repository(session: AsyncSession = Depends(get_session)) -> Repo:
    return Repo(session)


def get_service(repo: Repo = Depends(get_repository)) -> Service:
    return Service(repo)


ServiceDep = Annotated[Service, Depends(get_service)]
