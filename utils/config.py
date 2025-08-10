from pathlib import Path
from aiogram.utils.i18n import I18n, ConstI18nMiddleware
from apscheduler.executors.pool import ThreadPoolExecutor
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from dotenv import load_dotenv
import os
from redis import Redis
from database.crud import UserManagementBase
from aiogram.fsm.storage.redis import RedisStorage



load_dotenv()

storage = RedisStorage.from_url(os.getenv("REDIS_URL"),state_ttl=3600)

bot_token = os.getenv('BOT_TOKEN')
admin_id = int(os.getenv('ADMIN_ID'))


users_mng = UserManagementBase()

r = Redis.from_url('redis://localhost:6379/2')

job_stories = {
    'default': SQLAlchemyJobStore(url='sqlite:///jobs.db'),
}

executor = {
    'default': ThreadPoolExecutor(max_workers=10)
}

scheduler = AsyncIOScheduler(job_stories=job_stories, executor=executor)


# i18n = I18n(path=Path(path_i18n),
#             default_locale='en',
#             domain='messages'
#             )

# i18_middlewares = ConstI18nMiddleware(i18n=i18n, locale='en')

user_languages = {'🇺🇸':'en',
             '🇷🇺':'ru',
             '🇮🇱':'he'
             }