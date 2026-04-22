from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os

# التوكن سيأتي من السيرفر (Render لاحقًا)
TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("START WORKS")
    await update.message.reply_text("👋 البوت يعمل الآن")

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("💳 تم تنفيذ أمر buy")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("buy", buy))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()