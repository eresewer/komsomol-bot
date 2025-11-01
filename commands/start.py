from telegram.ext import CommandHandler

async def start(update, context):
    await update.message.reply_text(
        "Привет! 👋\n\n"
        "Я бот комсомола.\n\n"
        "Команды:\n"
        "/top — показать топ\n"
        "/addtop — подать заявку в топ\n"
        "/verif — верификация\n"
    )

start_handler = CommandHandler("start", start)
