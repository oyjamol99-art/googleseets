import asyncio
import os
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message


def load_bot_token() -> str:
    token = os.getenv("BOT_TOKEN")
    if token:
        return token.strip()
    env_path = Path(__file__).resolve().parent / ".env"
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            if key.strip() == "BOT_TOKEN":
                return value.strip().strip('"').strip("'")
    raise RuntimeError("BOT_TOKEN topilmadi. .env faylida BOT_TOKEN ni kiriting.")


TOKEN = load_bot_token()

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Assalomu alaykum! 👋\n\n"
        "🧮 Math Master botiga xush kelibsiz!\n\n"
        "Bu bot orqali matematik bilimlaringizni sinab ko‘rishingiz mumkin."
    )


async def main():
    print("Math Master bot ishga tushdi!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())