
from telegram import Update
from telegram.ext import CommandHandler, ContextTypes

async def cmd_hello(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("hello, world 👋")

def register(app):
    app.add_handler(CommandHandler("hello", cmd_hello))
