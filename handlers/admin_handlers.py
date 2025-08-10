import json
from aiogram import Router, F
from aiogram.exceptions import TelegramForbiddenError
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, InlineKeyboardMarkup, ReplyKeyboardRemove
import logging
from utils.bot_instance import bot
from utils.config import users_mng
from utils.keyboards import btn_cancel
from utils.other import is_admin
from utils.state_models import AdminStates

admin_router = Router()




