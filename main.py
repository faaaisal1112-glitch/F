import os
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text="أهلاً بك! البوت يعمل.")

if __name__ == '__main__':
application = ApplicationBuilder().token(.environ.get('BOT_TOKEN')('9060296550:AAFZzFwxk2-
abwMawy8ncpzhHGEVl6EnnRs')).build()

    
    start_handler = CommandHandler('start', start)
    application.add_handler(start_handler)
    
    application.run_polling()
