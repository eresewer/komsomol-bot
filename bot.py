import asyncio
from telegram.ext import Application

from config import TOKEN
from commands.start import start_handler
from commands.top import top_handler
from commands.addtop import addtop_handler

async def main():
    print("🚀 Launching bot...")

    app = Application.builder().token(TOKEN).build()

    # Подключаем команды
    app.add_handler(start_handler)
    app.add_handler(top_handler)
    app.add_handler(addtop_handler)

    print("✅ Bot is running...")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()

    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
