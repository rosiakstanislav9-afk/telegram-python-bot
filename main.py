

import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🐍 Вітаю! Я Python Bot.\n\n"
        "Надішли мені Python-код, і я допоможу його виконати.\n"
        "Поки що доступний тестовий режим."
    )

async def code_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    code = update.message.text

    await update.message.reply_text(
        "📥 Код отримано!\n\n"
        "Для виконання потрібен підключений ізольований Python-рушій."
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, code_handler))
    app.run_polling()

if __name__ == "__main__":
    main()
