import pytest_asyncio

from rag_enterprise.database.session import SessionLocal, engine


@pytest_asyncio.fixture
async def db_session():
    """
    Cria uma sessão de BD para cada teste
    e garante limpeza dos recursos.
    """

    async with SessionLocal() as session:
        yield session

    await engine.dispose()
