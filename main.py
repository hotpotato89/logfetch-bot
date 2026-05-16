from aiogram import Bot, Dispatcher, types
import asyncio
from config import settings

TOKEN = settings.bot_token

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def echo(message: types.Message):
    await message.answer(f'Привет, я бот! ты написал: \n{message.text}')

async def run_bot():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(run_bot())