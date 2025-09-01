
from telegram import Update
from telegram.ext import CommandHandler, ContextTypes

async def cmd_ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("pong")

def register(app):
    app.add_handler(CommandHandler("ping", cmd_ping))
