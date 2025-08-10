from datetime import datetime, timedelta
from aiogram.types import Message, CallbackQuery
from aiogram import F
from apscheduler.triggers.date import DateTrigger
from middlewares.add_user_middleware import AddUserMiddleware
from utils.keyboards import *
from aiogram import Router
from aiogram.filters import Command
from aiogram.utils.i18n import gettext as _
from utils.state_models import UserStates
from utils.config import scheduler, user_languages, users_mng
from aiogram.fsm.context import FSMContext

user_router = Router()


user_router.message.middleware(AddUserMiddleware())
user_router.callback_query.middleware(AddUserMiddleware())




@user_router.message(Command('start'))
async def start(message: Message, state: FSMContext):
    await message.answer("<b>Привет!.</b>\n"
                         "Я покажу, как автоматизация и автоворонки могут увеличить ваш доход и сократить рутину.",
                         reply_markup=btn_start()
                         )

@user_router.callback_query(F.data == 'start_bot')
async def get_main_menu(callback: CallbackQuery, state: FSMContext):
    await callback.bot.edit_message_text(
        "🚀 Готов увеличить продажи и сэкономить время?\n"
        "Уже более 30 бизнесов сэкономили в сумме 500+ часов и повысили прибыль с помощью моих решений!."
        " Выбери нужный раздел, и я покажу конкретные решения под твой бизнес!",
        chat_id=callback.message.chat.id,
        message_id=callback.message.message_id,
        reply_markup=btn_home()
    )

    await callback.answer()


# @user_router.callback_query(F.data.startswith("lang:"))
# async def change_lang_for_user(callback: CallbackQuery, state: FSMContext):
#     try:
#         callback_type,user_id,user_lang = callback.data.split(":")
#     except ValueError:
#         await callback.message.answer("select your language on the keyboard")
#     else:
#         await users_mng.set_user_lang(user_id, user_lang)
#         await callback.message.answer("Your language has been changed, restart the bot at /start")
#         await state.clear()
#     await callback.answer()
#
# @user_router.callback_query(F.data == 'cancel')
# async def cancel_func(message: Message,state: FSMContext):
#     await state.clear()
#     await start(message, state)




# @user_router.message(Command('help'))
# async def help_func(message: Message):
#     await message.reply('Можешь связаться с нужным тебе администратором',
#                         reply_markup=)


@user_router.message(F.text == '❌ Отменить')
async def cancel_func(message: Message,state: FSMContext):
    await state.clear()
    await message.answer(
        'Действие отменено',
        reply_markup=btn_home()
    )