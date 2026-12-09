
import asyncio
import logging

from aiogram import Bot, Dispatcher
from config.settings import token

from handlers.start import rt as start
from handlers.yordam import rt as yordam
from handlers.barsa import rt as barsa
from handlers.menyu import rt as menyu



dp = Dispatcher()

async def main():
    bot = Bot(token=token)

    dp.include_router(start)
    dp.include_router(yordam)
    dp.include_router(barsa)
    dp.include_router(menyu)

    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())




