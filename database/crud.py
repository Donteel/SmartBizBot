import logging
from functools import wraps
from typing import Sequence, Any

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy import select, BigInteger, and_, Row, RowMapping
from database.base_model import UserModel, engine
from sqlalchemy.exc import IntegrityError
from pydantic_models.user_obj import UserObject

AsyncSessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


# декоратор сессии
def with_session(func):
    """Декоратор для автоматического создания и закрытия сессии"""
    @wraps(func)
    async def wrapper(self, *args, **kwargs):  # `self` здесь будет передан автоматически
        async with self.session_factory() as session:
            try:
                return await func(self, session, *args, **kwargs)  # Передаём `session`
            except Exception as e:
                await session.rollback()
                logging.error(f"Ошибка в {func.__name__}: {e}")
                raise
    return wrapper


class UserManagementBase:

    __instance = None

    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self):
        self.session_factory = AsyncSessionLocal

    def __del__(self):
        self.__instance = None


    @with_session
    async def create_user(self,session: AsyncSession,user_data: UserObject):

        user = UserModel(
            id=user_data.user_id,
            username=user_data.username,
            language=user_data.lang
        )

        try:
            session.add(user)
            await session.commit()
            return True
        except IntegrityError as e:
            logging.error(e)
            await session.rollback()
            return False

    # @with_session
    # async def set_user_lang(self,session: AsyncSession,user_id: int,new_lang: str):
    #     stmt = await session.execute(
    #         select(
    #             UserModel
    #         ).where(
    #             UserModel.id == user_id
    #         )
    #     )
    #     user = stmt.scalar_one_or_none()
    #     if user:
    #         try:
    #             user.lang = new_lang
    #             await session.commit()
    #         except Exception as e:
    #             await session.rollback()
    #             logging.error("Информация о языке не была изменена, произошла ошибка:\n",e.__dict__)
    #             return False
    #         return True

    @with_session
    async def get_user(self, session: AsyncSession, tg_id: BigInteger) -> UserObject | bool:

        stmt = await session.execute(select(UserModel).where(UserModel.id==tg_id))
        result = stmt.scalar_one_or_none()
        if result:
            user = UserObject.model_validate(result.__dict__)
            return user
        else:
            return False


    @with_session
    async def get_user_ids(self,session: AsyncSession) -> Sequence[Row | RowMapping | Any]:

        stmt = await session.execute(select(UserModel.id))
        result = stmt.scalars().all()
        if result:
            return result


    # @with_session
    # async def login_logout_user(self, session: AsyncSession, user_id, status: bool):
    #     stmt = await session.execute(select(UserModel).where(UserModel.id == user_id))
    #     user = stmt.scalars().first()
    #
    #     if user:
    #         try:
    #             user.is_authenticated=status
    #             await session.commit()
    #         except IntegrityError as e:
    #             logging.error(e)


    @with_session
    async def check_user(self,session: AsyncSession,tg_id):

        stmt = await session.execute(
            select(UserModel.id).where(UserModel.id==tg_id)
        )

        result = stmt.scalar()
        if result:
            return True
        else:
            return False


    # @with_session
    # async def get_auth(self,session: AsyncSession,tg_id):
    #     stmt = await session.execute(
    #         select(UserModel.is_authenticated).where(UserModel.id==tg_id)
    #     )
    #     result = stmt.scalar_one_or_none()
    #
    #     return result


    # @with_session
    # async def get_role(self,session: AsyncSession,user_id):
    #     stmt = await session.execute(select(UserModel.role).where(UserModel.id==user_id))
    #     result = stmt.scalar_one_or_none()
    #     return result

