import asyncio
import logging
import os
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from dotenv import load_dotenv

from handlers import router

# Configure logging
logging.basicConfig(level=logging.INFO)

async def main() -> None:
    # Load environment variables
    load_dotenv()
    TOKEN = os.getenv("BOT_TOKEN")
    
    if not TOKEN:
        logging.error("BOT_TOKEN is not set in .env file.")
        return

    # Initialize Bot and Dispatcher
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    
    # Include routers
    dp.include_router(router)
    
    # Start polling
    logging.info("Starting bot polling...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
