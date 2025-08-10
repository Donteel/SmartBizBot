import logging
from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message, CallbackQuery
from aiogram.utils.i18n import gettext as _

from pydantic_models.user_obj import UserObject
from utils.bot_instance import bot
from utils.config import users_mng
from utils.keyboards import btn_link
from utils.other import get_user_from_event


class AddUserMiddleware(BaseMiddleware):

    def __init__(self):
        pass

    async def __call__(self,
                       handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
                       event: Message | CallbackQuery,
                       data: Dict[str, Any]
                       ):

        logging.info('Проверка регистрации пользователя.')

        user = UserObject(
            user_id=event.from_user.id,
            lang=event.from_user.language_code,
            username=event.from_user.username
        )

        if not await users_mng.check_user(user.user_id):
            await users_mng.create_user(user)

        return await handler(event, data)