from aiogram import Bot, Dispatcher
from decouple import config

bot_id = config('BOT_ID')
bot_token = config("BOT_TOKEN")
bot = Bot(token=bot_token)
dp = Dispatcher()

