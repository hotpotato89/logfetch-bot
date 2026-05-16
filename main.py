from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio
import aiohttp

from config import settings

TOKEN = settings.bot_token

PROJECTS = {
    "user-center": "https://user-center-xxro.onrender.com",
    "kill-center": "https://kill-center-api.onrender.com",
}

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("status"))
async def api_status(message: types.Message):
    args = message.text.split() # type: ignore
    if len(args) < 2:
        await message.answer("Укажи проект: /status user-center или kill-center")
        return

    target = args[1].lower()
    if target not in PROJECTS:
        await message.answer(f"Неизвестный проект: {target}")
        return

    url = f"{PROJECTS[target]}/health"

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=5) as response:
                if response.status == 200:
                    await message.answer(f"✅ {target}: доступен")
                else:
                    await message.answer(f"⚠️ {target}: статус {response.status}")
    except asyncio.TimeoutError:
        await message.answer(f"❌ {target}: не отвечает (таймаут)")
    except aiohttp.ClientError as e:
        await message.answer(f"❌ {target}: ошибка соединения ({str(e)})")

async def run_bot():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(run_bot())