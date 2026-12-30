import asyncio
from aiogram import Bot, Dispatcher

import config
from database.db import init_db
from handlers.start import router as start_router
from handlers.orders import router as orders_router
from handlers.admin import router as admin_router

async def main():
    init_db()
    bot = Bot(token=config.BOT_TOKEN)
    db = Dispatcher()

    db.include_router(start_router)
    db.include_router(admin_router)
    db.include_router(orders_router)

    print("Bot is running...🚀")
    await db.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())    

