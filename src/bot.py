import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from src.agent import run_agent

load_dotenv()

# Handler 1: Handles the /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    await update.message.reply_text(f"Hi! I am SIT Campus Assistant. Your Telegram ID: {user_id}")


# Handler 2: Handles normal text messages
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    user_id = str(update.effective_user.id)

    reply = run_agent(user_text, user_id=user_id)

    await update.message.reply_text(reply)


if __name__ == "__main__":
    token = os.getenv("TELEGRAM_BOT_TOKEN")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Campus Assistant Bot is polling... Press Ctrl+C to stop.")

    app.run_polling()