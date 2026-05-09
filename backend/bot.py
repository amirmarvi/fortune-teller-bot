import os
import logging
from telegram import Update, LabeledPrice
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, PreCheckoutQueryHandler, MessageHandler, filters
from dotenv import load_dotenv
import sys
from pathlib import Path

load_dotenv()

backend_path = Path(__file__).resolve().parent
sys.path.append(str(backend_path))
from core.services import UserService, PaymentService

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "your_bot_token_here")
MINI_APP_URL = os.getenv("MINI_APP_URL", "https://your-mini-app-url.com")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    UserService.get_or_create_user(user.id, user.username)
    await update.message.reply_text(
        f"Hi {user.first_name}! 🥠 Welcome to the Fortune Cookie Bot.",
        reply_markup={"inline_keyboard": [[{"text": "Open App", "web_app": {"url": MINI_APP_URL}}]]}
    )

async def successful_payment_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    payment = update.message.successful_payment
    user_id = update.effective_user.id
    UserService.update_premium_status(user_id, True)
    await update.message.reply_text("Premium unlocked! 🌟")

if __name__ == '__main__':
    if TOKEN != "your_bot_token_here":
        application = ApplicationBuilder().token(TOKEN).build()
        application.add_handler(CommandHandler('start', start))
        application.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT, successful_payment_callback))
        application.run_polling()
