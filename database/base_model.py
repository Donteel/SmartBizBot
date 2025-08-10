import datetime
from zoneinfo import ZoneInfo
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, AsyncAttrs, async_sessionmaker
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase, relationship
from sqlalchemy import ForeignKey, func, BigInteger, DateTime

engine = create_async_engine("postgresql+asyncpg://admin:smartbiz@45.153.191.173/smartbizbot",echo=True)

# Настройка движка и фабрики сессий
AsyncSessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


class Base(AsyncAttrs, DeclarativeBase):
    pass


class AbstractModel(Base):
    __abstract__ = True
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    created_at = mapped_column(DateTime(timezone=True),server_default=func.now())


class UserModel(AbstractModel):
    __tablename__ = 'users' # noqa
    id = mapped_column(BigInteger,primary_key=True)
    username: Mapped[str] = mapped_column(unique=True,nullable=True)
    # number_phone: Mapped[str] = mapped_column(unique=True,nullable=False)
    language: Mapped[str] = mapped_column(unique=True,nullable=False)


async def create_tables():
    # Создание всех таблиц на основе моделей
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)