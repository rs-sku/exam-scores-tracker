import asyncio
import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool

from api.main import app
from api.dependencies import get_service
from api.models import Base, Subject
from api.repo import Repo
from api.service import Service
from api.settings import Settings
import pytest_asyncio
from httpx import AsyncClient, ASGITransport


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest_asyncio.fixture(scope="function")
async def test_session():
    engine = create_async_engine(
    f"postgresql+asyncpg://{Settings.POSTGRES_USER}:{Settings.POSTGRES_PASSWORD}@{Settings.POSTGRES_HOST}:"
    f"{Settings.POSTGRES_PORT}/{Settings.POSTGRES_DB}",
)
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    async_session = async_sessionmaker(engine, expire_on_commit=False)
    session = async_session()
    
    yield session
    
    await session.close()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.fixture(scope="function")
def test_repo(test_session):
    return Repo(test_session)

@pytest.fixture(scope="function")
def test_service(test_repo):
    return Service(test_repo)

@pytest_asyncio.fixture(scope="function")
async def client(test_service):  
    def override_get_service():
        return test_service
        
    app.dependency_overrides[get_service] = override_get_service
    
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:  
        yield client
        
    app.dependency_overrides.clear()

@pytest_asyncio.fixture(scope="function")
async def test_data(test_session):
    subjects = [
        Subject(name="Математика"),
        Subject(name="Русский язык"),
        Subject(name="Физика"),
    ]
    test_session.add_all(subjects)
    await test_session.commit()
    
    return {"subjects": subjects}