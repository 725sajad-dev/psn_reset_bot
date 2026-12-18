
import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="استعادة كلمة مرور PlayStation",
            url="https://www.playstation.com/support/account/password-reset-psn/"
        )]
    ])

    await message.answer(
        "أهلاً بك في خدمة مساعدة حسابات PlayStation 🎮\n\n"
        "اضغط الزر للانتقال إلى صفحة الاستعادة الرسمية من Sony.\n"
        "لا ترسل رمز التحقق أو كلمة المرور إلى أي شخص.",
        reply_markup=keyboard
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
