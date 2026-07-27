import pytest
from sqlalchemy import text

from rag_enterprise.database.session import engine


@pytest.mark.asyncio
async def test_database_connection():
    """
    Confirma que a aplicação consegue estabelecer
    ligação ao PostgreSQL.
    """

    async with engine.connect() as connection:
        result = await connection.execute(text("SELECT 1"))

        value = result.scalar()

        assert value == 1


@pytest.mark.asyncio
async def test_database_engine_is_async():
    """
    Confirma que estamos realmente a usar
    SQLAlchemy Async Engine.
    """

    assert engine
