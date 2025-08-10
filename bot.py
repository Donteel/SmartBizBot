from handlers import user_handlers, admin_handlers
from database.base_model import create_tables
from middlewares.language_middleware import MyI18nMiddleware
# from middlewares.language_middleware import MyI18nMiddleware
from utils.schedule_tasks import scheduler
from utils.bot_instance import dp, bot
import asyncio
import logging

# from utils.config import i18n


async def main():

    # проброска роутеров # noqa
    dp.include_router(user_handlers.user_router)
    dp.include_router(admin_handlers.admin_router)

    # # проброска языкового определения # noqa
    #
    # dp.message.middleware(MyI18nMiddleware(i18n=i18n))
    # dp.callback_query.middleware(MyI18nMiddleware(i18n=i18n))

    # создание таблиц
    await create_tables()

    # старт планировщика задач
    scheduler.start()

    try:
        logging.info('все таблицы созданы')
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot, dispatcher=dp, polling_timeout=60)

    finally:
        await bot.session.close()  # Закрываем сессию бота
        logging.info('Bot session closed')


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info('Shutting down bot...')