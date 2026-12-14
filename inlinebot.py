from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from config import TOKEN

import asyncio

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = ReplyKeyboardBuilder()
    kb.button(text="Привет")
    await message.answer(
        "Нажми кнопку!",
        reply_markup=kb.as_markup()
                        )

@dp.message(F.text == "Привет")
async def hello(message: types.Message):
    await message.answer("Привет-привет!")


async def main():
    await dp.start_polling(bot)

asyncio.run(main())