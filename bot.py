import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.ext import MessageHandler, filters

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Токен вашего бота (ЗАМЕНИТЕ НА СВОЙ!)
BOT_TOKEN = "8314619681:AAGshzdzn-AsXQC5J6_cXoGHg9boBMscEC0"

# Обработчик команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("Смотреть видео", callback_data="watch_video")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "👋 Добро пожаловать! Я бот подолога.\n\n"
        "Нажмите кнопку ниже чтобы получить материалы:",
        reply_markup=reply_markup
    )

# Обработчик кнопки "Смотреть видео"
async def handle_watch_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    # ВАШИ РЕАЛЬНЫЕ FILE_ID (ЗАМЕНИТЕ!)
    files = [
        {"type": "video", "file_id": "BAACAgIAAxkBAAMkaKTA-TCxU0tG09ku95qRqBY2jKQAA4YAAkQYKEl_jAt3fSLVyTYE", "caption": "🎬 Видео 1: Экзостоз"},
        {"type": "video", "file_id": "BAACAgIAAxkBAAMmaKTBDwx9Ivi1TyRTSty-pLc5BuoAAgKGAAJEGChJqYVLIhPf2do2BA", "caption": "🎬 Видео 2: Грибок"},
        {"type": "document", "file_id": "BQACAgIAAxkBAAMoaKTBHkrBifKIOtNMk9aUtglu6PkAAgaGAAJEGChJ3Fh5AAEDuEcGNgQ", "caption": "📄 PDF 1: Трещины на стопах"},
        {"type": "document", "file_id": "BQACAgIAAxkBAAMqaKTBMI-EFGzB05FSyCeagpTa2FcAAgeGAAJEGChJ8uWABPw1mUc2BA", "caption": "📄 PDF 2: При сахарном диабете 2 типа"},
        {"type": "document", "file_id": "BQACAgIAAxkBAAMsaKTBN4dNSl2auMi9zxQp_v77ZPgAAgiGAAJEGChJEhqZMMTWu_I2BA", "caption": "📄 PDF 3: Предотвратить осложнения"},
    ]
    
    # Отправляем все файлы
    for file in files:
        if file["type"] == "video":
            await query.message.reply_video(
                video=file["file_id"], 
                caption=file["caption"]
            )
        else:
            await query.message.reply_document(
                document=file["file_id"], 
                caption=file["caption"]
            )
    
    # Кнопки услуг после всех файлов
    keyboard = [
        [InlineKeyboardButton("Записаться на приём", callback_data="book_appointment")],
        [InlineKeyboardButton("Записаться на онлайн консультацию", callback_data="online_consultation")],
        [InlineKeyboardButton("Купить подборку обуви", callback_data="buy_shoes_collection")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.message.reply_text(
        "📚 Вы получили все материалы!\n\n"
        "Теперь выберите услугу:",
        reply_markup=reply_markup
    )

# Обработчик выбора услуги
async def handle_service(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    service_names = {
        "book_appointment": "запись на приём",
        "online_consultation": "онлайн консультацию", 
        "buy_shoes_collection": "покупку подборки обуви"
    }
    
    service = service_names.get(query.data, "услугу")
    
    await query.message.reply_text(
        f"✅ Отлично! Вы выбрали {service}.\n\n"
        "📞 Свяжитесь с нами в Telegram: @oksana_jitko\n"
        "Мы ответим в течение 15 минут!"
        # УБРАЛ parse_mode!
    )

# Основная функция
def main():
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Обработчики команд
    application.add_handler(CommandHandler('start', start))
    
    # Обработчики кнопок
    application.add_handler(CallbackQueryHandler(handle_watch_video, pattern='^watch_video$'))
    application.add_handler(CallbackQueryHandler(handle_service, pattern='^(book_appointment|online_consultation|buy_shoes_collection)$'))
    
    print("✅ Бот запущен и готов к работе!")
    print("📱 Откройте Telegram и напишите /start вашему боту")
    application.run_polling()

if __name__ == "__main__":
    main()