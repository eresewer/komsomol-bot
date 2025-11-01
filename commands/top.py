from telegram.ext import CommandHandler

async def top(update, context):
    try:
        with open("data/top.txt", "r", encoding="utf-8") as f:
            top_data = f.read()
    except FileNotFoundError:
        top_data = "⚠️ Топ не найден!"
    await update.message.reply_text(top_data)

top_handler = CommandHandler("top", top)
