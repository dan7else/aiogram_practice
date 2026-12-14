from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config import TOKEN
import asyncio

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = InlineKeyboardBuilder() 
    kb.button(text="2", callback_data="answer:2")
    kb.button(text="3", callback_data="answer:3")
    kb.button(text="4", callback_data="answer:4")
    kb.adjust(3)

    await message.answer("Сколько будет 2+2?", reply_markup=kb.as_markup())

@dp.callback_query(F.data.startswith("answer:"))
async def handle_answer(callback: types.CallbackQuery):
    choice = callback.data.split(":")[1]

    if choice == "4":
        await callback.message.answer("Верно!")
    else:
        await callback.message.answer(f"Ты выбрал {choice}, а правильно - 4")
    
    await callback.answer() 

async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())