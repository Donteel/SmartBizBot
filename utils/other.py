import asyncio
import logging
from datetime import datetime, timedelta
from functools import wraps

from aiogram.types import Message, CallbackQuery
from aiogram.utils.i18n import gettext as _
from apscheduler.triggers.date import DateTrigger

from pydantic_models.user_obj import UserObject
from utils.bot_instance import bot
from aiogram.fsm.state import State
from apscheduler.jobstores.base import JobLookupError
from utils.config import scheduler, storage,admin_id
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.base import StorageKey
from utils.keyboards import btn_link, btn_home
from utils.state_models import UserStates


# Создаём контекст для определённого пользователя
async def state_for_user(user_id) -> FSMContext:
    key = StorageKey(chat_id=user_id,user_id=user_id,bot_id=7998421292)
    context = FSMContext(storage=storage, key=key)
    return context


# устанавливает состояние для указанного пользователя
async def set_state_for(id_list:list,state_class: State):
    for user_id in id_list:
        state = await state_for_user(user_id)
        await state.set_state(state_class)


# # удаляет сообщение из чата/канала/группы
# async def delete_message(chat_id: int,id_message: int) -> None:
#
#     logging.info(f'Попытка удаления поста номер {id_message} из группы {chat_id}')
#     try:
#         await bot.delete_message(chat_id,id_message)
#     except Exception as e:
#         logging.error(f'Произошла ошибка при удалении сообщения\n {e}')
#     else:
#         logging.info('Пост был успешно удален из группы')



async def delete_message(chat_id,message_id):
    try:
        await bot.delete_message(
            chat_id=chat_id,
            message_id=message_id
        )
    except Exception as e:
        logging.error("Сообщение не удалено.", e.__dict__)


# async def check_member_status(bot_obj: Bot,user_id: int, group_id: int) -> bool:
#     try:
#
#         member = await bot_obj.get_chat_member(group_id,user_id)
#         print(member.status)
#         return member.status in ['member', 'administrator', 'creator']
#     except TelegramBadRequest as e:
#         logging.error('При проверке пользователя на подписку произошла ошибка,'
#                       ' неверный ID группы или пользователь не подписан'
#                       f'{e.__dict__}')
#         return False


# функция отмены задачи
def schedule_cancel(schedule_id):
    try:
        scheduler.remove_job(schedule_id)
    except JobLookupError as e:
        logging.error(f"Произошла ошибка остановки задачи № {schedule_id}\n"
                      f"{e}")
        return False
    except Exception as e:

        logging.error("Произошла непредвиденная ошибка удаления задачи\n"
                      f"{e}")
        return False
    return True


def get_user_from_event(event: Message | CallbackQuery):

    if isinstance(event, Message):
        user = UserObject(
            user_id=event.from_user.id,
            lang=event.from_user.language_code,
            username=event.from_user.username
        )
        return user

    elif isinstance(event, CallbackQuery):

        user = UserObject(
            user_id=event.from_user.id,
            lang=event.from_user.language_code,
            username=event.from_user.username
        )
        return user



def is_admin(func):
    @wraps(func)

    async def wrapper(event: Message | CallbackQuery,state: FSMContext,*args, **kwargs):

        user_id = get_user_from_event(event)


        if user_id == int(admin_id):
            return await func(event,state,*args,**kwargs)

        elif user_id is None:

            logging.error("Ошибка, ID пользователя не определен")
            raise ValueError


    return wrapper