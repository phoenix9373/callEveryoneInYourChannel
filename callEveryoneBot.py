import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("7605595830:AAH8TX_NDuU3nnn2QEiKwCPYWguYt90Q59U")

async def everyone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    admins = await context.bot.get_chat_administrators(chat_id)

    mentions = []
    for admin in admins:
        user = admin.user
        if user.username:
            mentions.append(f"@{user.username}")
        else:
            mentions.append(f"[{user.first_name}](tg://user?id={user.id})")

    message = " ".join(context.args) or "전체 알림!"
    text = f"{message}\n\n" + " ".join(mentions)

    await context.bot.send_message(chat_id=chat_id, text=text, parse_mode="Markdown")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("everyone", everyone))
app.run_polling()
