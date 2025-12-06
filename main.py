import asyncio
import logging
import requests

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart, StateFilter
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

from config import API_TOKEN, URL
from keyboards import menu_keyboard


logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher(storage=MemoryStorage())


class CharacterState(StatesGroup):
    waiting_for_name = State()


@dp.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer(
        text="👋 Salom! Men *Harry Potter* qahramonlari haqida ma'lumot beruvchi botman.\n\n"
             "Quyidagi menyudan kerakli bo‘limni tanlang:",
        reply_markup=menu_keyboard,
        parse_mode="Markdown"
    )


@dp.message(F.text == "📚 Ma'lumotlarni Olish")
async def get_data(message: Message, state: FSMContext):
    await message.answer("🔍 Harry Potter kinosidan kerakli qahramon ismini kiriting (masalan: *Harry Potter*):", parse_mode="Markdown")
    await state.set_state(CharacterState.waiting_for_name)


@dp.message(StateFilter(CharacterState.waiting_for_name))
async def fetch_character_info(message: Message, state: FSMContext):
    name = message.text.lower()
    response = requests.get(URL)
    
    if response.status_code != 200:
        await message.answer("⚠️ API bilan bog‘lanishda xatolik yuz berdi.")
        await state.clear()
        return

    data = response.json()
    result = None

    for char in data:
        if name in char["name"].lower():
            result = char
            break
        
    if result:
        info = (
            f"🧙‍♂️ *Ism:* {result['name']}\n"
            f"🏠 *Uy:* {result.get('house', 'Nomaʼlum')}\n"
            f"🧬 *Nasl:* {result.get('ancestry', 'Nomaʼlum')}\n"
            f"🧠 *Jinsi:* {result.get('gender', 'Nomaʼlum')}\n"
            f"🎂 *Tug‘ilgan sana:* {result.get('dateOfBirth', 'Nomaʼlum')}\n"
            f"🪄 *Sehrli tayoq:* {result['wand'].get('wood', 'Nomaʼlum')} yog‘och, {result['wand'].get('core', 'Nomaʼlum')} yadro\n"
            f"🧍‍♂️ *Aktor:* {result.get('actor', 'Nomaʼlum')}\n"
            f"❤️ *Tirik:* {'Ha' if result.get('alive') else 'Yo‘q'}"
        )
        if result.get("image"):
            await message.answer_photo(photo=result["image"], caption=info, parse_mode="Markdown")
        else:
            await message.answer(info, parse_mode="Markdown")
    else:
        await message.answer("😕 Bunday qahramon topilmadi. Iltimos, to‘g‘ri ism kiriting (masalan: *Hermione Granger*).", parse_mode="Markdown")

    await state.clear()


@dp.message(F.text == "ℹ️ Yordam")
async def help_cmd(message: Message):
    await message.answer(
        "🪄 *Yordam bo‘limi:*\n\n"
        "1️⃣ '📚 Ma'lumotlarni Olish' — Qahramon ismini yozing va ma'lumot oling.\n"
        "2️⃣ '⚙️ Sozlamalar' — Bot sozlamalari (hozircha mavjud emas).\n"
        "3️⃣ '👨‍💼 Admin bilan aloqa' — Admin bilan bog‘laning.",
        parse_mode="Markdown"
    )


@dp.message(F.text == "⚙️ Sozlamalar")
async def settings_cmd(message: Message):
    await message.answer("⚙️ Hozircha hech qanday sozlama mavjud emas, lekin tez orada bo‘ladi 😉")


@dp.message(F.text == "👨‍💼 Admin bilan aloqa")
async def contact_admin_cmd(message: Message):
    await message.answer("👨‍💻 Admin: @mirolimov_a\n📨 Xabaringizni shu yerga yuboring.")


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
