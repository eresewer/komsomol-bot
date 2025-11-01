from telegram.ext import (
    ConversationHandler,
    CommandHandler,
    MessageHandler,
    filters
)
from config import GROUP_ID
from utils.helpers import is_verified

ASK_INFO = 1

async def addtop(update, context):
    user_id = update.effective_user.id

    # ✅ Проверяем верификацию
    if not is_verified(user_id):
        await update.message.reply_text(
            "❌ Вы не верифицированы!\n"
            "Чтобы подать заявку, используйте: /verif"
        )
        return ConversationHandler.END

    await update.message.reply_text(
        "✏️ Введите ник и 5 хардестов через запятую.\n\n"
        "Пример:\nZenith, Acheron, Firework, The Rupture, Thinking Space, Shukketsu"
    )
    return ASK_INFO


async def addtop_receive(update, context):
    text = update.message.text
    user = update.effective_user

    message = (
        f"📝 Новая заявка!\n\n"
        f"От: {user.full_name} (@{user.username or 'нет'})\n\n"
        f"Данные: {text}"
    )

    await context.bot.send_message(chat_id=GROUP_ID, text=message)
    await update.message.reply_text("✅ Заявка отправлена!")
    return ConversationHandler.END


addtop_handler = ConversationHandler(
    entry_points=[CommandHandler("addtop", addtop)],
    states={
        ASK_INFO: [
            MessageHandler(filters.TEXT & ~filters.COMMAND, addtop_receive)
        ]
    },
    fallbacks=[]
)
