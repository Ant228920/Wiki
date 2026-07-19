from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from src.config import DATABASE_URL
from src.database.models import Base

engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

async def init_db():
    """Створює таблиці при старті, якщо їх ще немає."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)