import asyncio
import logging

from config import bot, dp, bot_id
from handlers import commands, fsm_add_task
from database import db as plans_db
from aiogram.types import BotCommand

from notifications.scheduler import start_scheduler


scheduler = None


async def set_command():
    commands_list = [
        BotCommand(command='start', description='Кнопка включения бота'),
        BotCommand(command='my_plans', description='Мои планы'),
        BotCommand(command='tasks', description='Вывод всех задач')
    ]

    await bot.set_my_commands(commands_list)


async def on_startup():
    global scheduler

    await plans_db.init_db()
    await set_command()

    scheduler = start_scheduler(bot, bot_id)

    print("Уведомления запущены!")


async def on_shutdown():
    if scheduler and scheduler.running:
        scheduler.shutdown()


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_task.router_fsm)

dp.startup.register(on_startup)
dp.shutdown.register(on_shutdown)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))