
#!/usr/bin/env python3
import os, importlib, pkgutil, sys
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

VERSION = os.getenv("TELEBRIDGE_VERSION", "0.1")

def load_plugins(application):
    try:
        import plugins
    except Exception as e:
        print(f"[telebridge] no plugins package: {e}")
        return
    for m in pkgutil.iter_modules(plugins.__path__):
        if m.name.startswith("_"):
            continue
        mod = importlib.import_module(f"plugins.{m.name}")
        if hasattr(mod, "register"):
            mod.register(application)
            print(f"[telebridge] loaded plugin: {m.name}")

async def cmd_version(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Telebridge {VERSION}")

async def cmd_health(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ok")

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        print("ERROR: TELEGRAM_BOT_TOKEN not set"); sys.exit(1)

    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("version", cmd_version))
    app.add_handler(CommandHandler("health", cmd_health))

    load_plugins(app)
    print("[telebridge] starting polling...")
    app.run_polling(close_loop=False)

if __name__ == "__main__":
    main()
