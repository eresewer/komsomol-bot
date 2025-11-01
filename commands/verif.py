import json
from telegram.ext import CommandHandler

async def verif(update, context):
    user_id = update.effective_user.id

    # Загружаем список
    try:
        with open("data/verif.json", "r", encoding="utf-8") as f:
            verif_list = json.load(f)
    except:
        verif_list = []

    if user_id in verif_list:
        await update.message.reply_text("✅ Вы уже верифицированы!")
        return

    verif_list.append(user_id)

    with open("data/verif.json", "w", encoding="utf-8") as f:
        json.dump(verif_list, f, indent=2)

    await update.message.reply_text("✅ Вы успешно верифицированы!")

verif_handler = CommandHandler("verif", verif)
