from aiogram.types import KeyboardButton, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
import logging

logging.basicConfig(level=logging.INFO)


# reply generator
def reply_keyboard_creator(buttons: tuple,resize_keyboard=True, adjust=1):
    keyboard = ReplyKeyboardBuilder()
    keyboard.add(*buttons)
    keyboard.adjust(adjust)
    return keyboard.as_markup(resize_keyboard=resize_keyboard)


# inline generator
def inline_keyboard_creator(buttons: tuple | list,adjust: int|list=1):
    keyboard = InlineKeyboardBuilder()
    for button in buttons:
        keyboard.row(*button)
    return keyboard.as_markup()

def btn_start():
    btn_1 = InlineKeyboardButton(text="✨ Начать!", callback_data="start_bot")
    return inline_keyboard_creator([[btn_1],])

def btn_home():
    btn_1 = InlineKeyboardButton(text="Воронки продаж — 🔄💰",callback_data="sales_funnels")
    btn_2 = InlineKeyboardButton(text="Обработка заявок — 📝⚡",callback_data="Application_processing")
    btn_3 = InlineKeyboardButton(text="Интеграция CRM — 🔗📊",callback_data="CRM_integration")
    btn_4 = InlineKeyboardButton(text="Авто-отчеты и аналитика — 📈📊",callback_data="Auto-reports_and_analytics")
    btn_5 = InlineKeyboardButton(text="Напоминания и уведомления — ⏰🔔",callback_data="Reminders_and_notifications")
    btn_6 = InlineKeyboardButton(text="Индивидуальные скрипты и боты — 🤖💻", callback_data="Custom_scripts_and_bots")
    btn_7 = InlineKeyboardButton(text="Онлайн-запись клиентов — 🖥️📅", callback_data="Online_customer_registration")
    btn_8 = InlineKeyboardButton(text="Маркетинговые рассылки — 📧📣", callback_data="Marketing_mailings")

    return inline_keyboard_creator([
        [btn_1],
        [btn_2],
        [btn_3],
        [btn_4],
        [btn_5],
        [btn_6],
        [btn_7],
        [btn_8]
    ]
    )



def btn_link(button_text: str, rules_link: str):

    btn_1 = InlineKeyboardButton(text=f'{button_text}', url=rules_link)

    return inline_keyboard_creator(
        [
            [btn_1]
        ]
    )


def btn_cancel():

    btn_1 = KeyboardButton(text='❌ Отменить')

    return reply_keyboard_creator((btn_1,))


def btn_lang(user_id:int,lang_dict: dict[str, str]):
    btn_list=[]
    for lang in lang_dict.items():
        btn_list.append([InlineKeyboardButton(text=lang[0], callback_data=f"lang:{user_id}:{lang[1]}")])

    return inline_keyboard_creator(btn_list)



# def btn_for_continue(user_lang:str):
#
#     btn_1 = InlineKeyboardButton(text=_("Read the instructions"), url=f"{website}{user_lang if user_lang != 'ru' else ''}")
#     btn_2 = InlineKeyboardButton(text=_("Continue"), callback_data='continue')
#
#     return inline_keyboard_creator(
#         [
#             [btn_1],
#             [btn_2]
#         ]
#     )