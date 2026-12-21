import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# قائمة الأسواق المتاحة
MARKETS = [
    ("EUR/USD OTC", "EUR/USD OTC"),
    ("SMART OTC", "SMART OTC"),
    ("GBP/USD OTC", "GBP/USD OTC"),
    ("USD/JPY OTC", "USD/JPY OTC")
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = []
    # إنشاء أزرار لكل سوق
    for market_name, market_id in MARKETS:
        keyboard.append([InlineKeyboardButton(market_name, callback_data=market_id)])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="اختر السوق للحصول على التوقع:",
        reply_markup=reply_markup
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    selected_market = query.data
    # هنا يتم تحديد التوقع (مثال ثابت للشرح)
    prediction = "بيع (Down)"
    timeframe = "2 دقيقة"
    
    response_text = (f"🔍 *السوق:* {selected_market}\n"
                     f"⏱ *الوقت:* {timeframe}\n"
                     f"📉 *التوقع:* {prediction}")
    
    await query.edit_message_text(text=response_text, parse_mode='Markdown')

if __name__ == '__main__':
    # ضع التوكين الخاص بك هنا
    TOKEN = '9060296550:AAH8mSLwS6qjzQ_HIQ5SfT9h88RbDCMA1RQ'
    application = ApplicationBuilder().token(TOKEN).build()

    application.add_handler(CommandHandler('start', start))
    application.add_handler(CallbackQueryHandler(button))

    application.run_polling()
