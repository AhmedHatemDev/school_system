from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine , async_sessionmaker,AsyncSession

DATABASE_URL = 'sqlite+aiosqlite:///./tete.db'

engine =  create_async_engine(DATABASE_URL)
session = async_sessionmaker(engine,class_=AsyncSession)

class Base(DeclarativeBase):
    pass


async def create_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def get_session():
    db = session()
    yield db
