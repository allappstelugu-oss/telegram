from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# BotFather nundi vachina token ikkada pettandi
TOKEN = "8341513791:AAHnavEblOIXRzFZHCpuVFnTEV5a4HsgPzY"

# /start command function
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! Nenu mee bot. 😊")

# main function
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
