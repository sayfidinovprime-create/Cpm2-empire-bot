import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "👑 CPM2 EMPIRE га хуш келибсиз!\n\n"
        "🚘 Машиналар каталоги тез орада!"
    )

@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer("CPM2 EMPIRE бот ишлаяпти!")

async def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN sozlanmagan!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
