import logging
from typing import Dict, Any

from aiogram.types import TelegramObject, Message, CallbackQuery
from aiogram.utils.i18n import I18nMiddleware

from utils.config import users_mng


class MyI18nMiddleware(I18nMiddleware):


    async def get_locale(self, event: TelegramObject | Message | CallbackQuery, data: Dict[str, Any]) -> str:
        logging.info('Сработал мидлвари определения языка')
        try:
            if isinstance(event, Message):
                user_data = await users_mng.get_user(event.from_user.id)
                logging.info(f'Возвращаю язык пользователя {user_data.lang}')
                return user_data.lang
            elif isinstance(event, CallbackQuery):
                user_data = await users_mng.get_user(event.message.chat.id)
                logging.info(f'Возвращаю язык пользователя {user_data.lang}')
                return user_data.lang
        except Exception as e:
            logging.error(f'---- Ошибка определения языка {e}')
        logging.info(f'Возвращаю язык пользователя EN')
        return 'en'