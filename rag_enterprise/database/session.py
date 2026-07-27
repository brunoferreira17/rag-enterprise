from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from rag_enterprise.core.config import settings

engine = create_async_engine(settings.database_url, echo=True)

SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_db() -> AsyncGenerator[AsyncSession, None]:

    db = SessionLocal()
    try:
        yield db
    finally:
        await db.close()
