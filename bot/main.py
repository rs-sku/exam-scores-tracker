import asyncio
import logging

import aiohttp
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand

from bot.routers import router
from bot.service import Service
from bot.settings import Settings


async def main() -> None:
    try:
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        bot = Bot(token=Settings.BOT_TOKEN)
        commands = [
            BotCommand(command="start", description="Перезапуск бота"),
            BotCommand(command="register", description="Регистрация"),
            BotCommand(command="enter_score", description="Добавление оценки"),
            BotCommand(command="view_scores", description="Просмотр оценок"),
        ]
        await bot.set_my_commands(commands)

        dp = Dispatcher(storage=MemoryStorage())
        dp.include_router(router)

        session = aiohttp.ClientSession()
        service = Service(session, Settings)
        dp["service"] = service

        await dp.start_polling(bot)
    finally:
        await session.close()


if __name__ == "__main__":
    asyncio.run(main())
