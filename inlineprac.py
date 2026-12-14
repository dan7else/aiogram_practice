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
    kb.button(text="Да")
    kb.button(text="Нет")
    kb.adjust(2) # <--- Кнопки будут в один ряд
    await message.answer(
        "Нажми кнопку!",
        reply_markup=kb.as_markup()
    )

@dp.message(F.text == "Да")
async def yes(message: types.Message):
    await message.answer("Отлично")

@dp.message(F.text == "Нет")
async def no(message: types.Message):
    await message.answer("Ну ладно, бывает.")

@dp.message(F.text)
async def catch_any_text(message: types.Message):
    await message.answer("Ты должен нажимать на кнопки!")



async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())