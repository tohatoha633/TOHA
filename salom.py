import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, types
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from deep_translator import GoogleTranslator  # 🔹 yangi kutubxona

TOKEN = "8266971582:AAGU8-Kq3KbmYU6YZ-eFasUhAkNVY8stIAU"  # o'z tokeningni shu yerga yoz
dp = Dispatcher()

# 🔹 Foydalanuvchilar ro‘yxati
users = set()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    users.add(message.from_user.id)
    count = len(users)

    text = f"""👋 <b>Salom!</b>
Men rasm yaratib beruvchi botman.

🖼️ <i>Iltimos, yaratmoqchi bo‘lgan rasmingizni o‘zbek, rus yoki ingliz tilida yozing.</i>

Bot avtomatik tarzda siz yozgan matnni ingliz tiliga tarjima qiladi va rasm yaratadi.

🧩 Misollar:
- O‘zbekcha: <b>"Qora mashina"</b>
- Ruscha: <b>"Красная роза"</b>
- Inglizcha: <b>"Beautiful landscape"</b>

👥 <b>Botdan foydalanuvchilar soni:</b> {count} ta
"""
    await message.answer(text)

@dp.message()
async def image_creator(message: types.Message):
    idea = message.text.strip()

    if not idea:
        await message.answer("❗ Iltimos, g‘oya matnini yuboring.")
        return

    await message.answer("🧠 Rasm yaratilmoqda, biroz kuting...")

    try:
        # 🔹 deep-translator bilan tarjima
        translated = GoogleTranslator(source='auto', target='en').translate(idea)
        image_url = f"https://image.pollinations.ai/prompt/{translated.replace(' ', '%20')}"

        await message.answer_photo(
            photo=image_url,
            caption=f"🖼 Rasm tayyor!\n📝 Inglizcha so‘rov: <i>{translated}</i>"
        )
    except Exception as e:
        await message.answer(f"❌ Xatolik: {e}\nRasmni yaratib bo‘lmadi, boshqa g‘oya yuborib ko‘ring.")

async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
