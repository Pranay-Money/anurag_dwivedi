from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)
from telegram.error import TimedOut
import os
import logging
from telegram import BotCommand

logging.basicConfig(level=logging.INFO)         

BOT_TOKEN = os.getenv("BOT_TOKEN")
PORT = int(os.getenv("PORT", 8080))
APP_URL = os.getenv("RAILWAY_PUBLIC_DOMAIN")
PHOTO_ID = "AgACAgUAAxkBAAMCae25bjWxamd8VDZCPeDbXqEtFnIAAuEPaxvEjnFXBj_KJNlSPmsBAAMCAAN5AAM7BA"
VIDEO_FILE_ID = "BAACAgUAAxkBAAMEae26pgPRfgaRXp4N_8Lt1djTDSgAAiQeAALEjnFXOxkYVYm3cXg7BA"

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN not found")

if not APP_URL:
    raise ValueError("RAILWAY_PUBLIC_DOMAIN not found")

WEBHOOK_URL = f"https://{APP_URL}/webhook"

async def error_handler(update, context):
    if isinstance(context.error, TimedOut):
        logging.warning("Telegram timeout")
    else:
        logging.exception("Unhandled error", exc_info=context.error)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    caption = (
        "Most Accurate Signals and Best Service by Anurag Dwivedi 😎\n\n"
        "Join Our Best Service ⬇️\n"
        "https://xreddyanna.com/\n"
        "https://merawa.link/reddyanna"
    )


    await update.message.reply_photo(
        photo=PHOTO_ID,
        caption=caption
    )

    await update.message.reply_video(
        video=VIDEO_FILE_ID
    )

async def askforhelponsite(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    text = (
        "For help on our website, please visit our support page"
    )

    await update.message.reply_text(text)

async def askforcontactonsite(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    text = (
        "For contact information, please visit our contact page"
    )

    await update.message.reply_text(text)

async def set_commands(app):
    await app.bot.set_my_commands([
        BotCommand("start", "Start the bot")
    ])

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("askforhelponsite", askforhelponsite))
    app.add_handler(CommandHandler("askforcontactonsite", askforcontactonsite))
    app.add_error_handler(error_handler)
    app.post_init = set_commands

    logging.info("Starting webhook")
    logging.info(f"Webhook URL: {WEBHOOK_URL}")

    app.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        webhook_url=WEBHOOK_URL,
        url_path="webhook",
        drop_pending_updates=True,
    )

if __name__ == "__main__":
    main()