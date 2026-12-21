import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text="أهلاً بك! البوت يعمل.")

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text="🔔 إشارة تداول جديدة.")

if __name__ == '__main__':
    application = ApplicationBuilder().token('9060296550:AAH8mSLwS6qjZQ_HIQ5SfT9h88RbDCMA1RQ').build()

    start_handler = CommandHandler('start', start)
    signal_handler = CommandHandler('signal', signal)

    application.add_handler(start_handler)
    application.add_handler(signal_handler)

    application.run_polling()
