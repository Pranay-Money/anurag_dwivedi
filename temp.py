from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
BOT_TOKEN = "8261368211:AAEboODzyxWPQAJkbFUzVqRoqcLqQ4ZUAAI"
async def get_file_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    msg = update.message

    if msg.photo:
        file_id = msg.photo[-1].file_id
        await msg.reply_text(f"Photo id:\n\n{file_id}")

    elif msg.video:
        file_id = msg.video.file_id
        await msg.reply_text(f"Video id:\n\n{file_id}")

    elif msg.video_note:
        file_id = msg.video_note.file_id
        await msg.reply_text(f"Video Note id:\n\n{file_id}")


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(
        MessageHandler(
            filters.PHOTO | filters.VIDEO | filters.VIDEO_NOTE,
            get_file_id
        )
    )

    print("Bot running... ")
    app.run_polling()


if __name__ == "__main__":
    main()