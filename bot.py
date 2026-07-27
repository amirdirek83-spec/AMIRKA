import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.request import HTTPXRequest

# ===== ВСТАВЬТЕ СВОЙ ТОКЕН =====
TOKEN = "8682656435:AAGZhKdFt6PogKAzbmhXwarThS5rRdGStSI"

PLAYERS = [
    "Гритт",
    "Готеалли",
    "Андертакер",
    "МАРУСЯ",
    "Келвин Клейн",
    "Тимикс",
    "Флоурезз",
    "Шон",
    "Маргот робби",
    "Цезий",
    "Оверлорд",
    "Ккперсон",
    "Ермитт",
    "Беливер",
    "Дескуел",
    "Амка",
    "Лерой",
    "Маз Без",
    "Велик",
    "Вертилеон",
    "Бодя психопат",
    "Витратт",
    "Игромил",
    "Таймвастер",
    "Гугл",
    "Тандер",
    "Тимоха",
    "Сими",
    "Нуд",
    "Варден",
    "Вандерфул",
    "Мп4",
    "Ксаф",
    "Каби",
    "Артадик",
    "Алимов",
    "Санакс",
    "Широсаги",
    "Йовергоки",
    "Бонбай",
    "Архитектор",
    "Гера",
    "Раджарик",
    "Вдохни",
    "Карен",
    "Бонбай",
    "Дождик",
    "Ломпи",
    "Шадоу",
    "Ярик Хако",
    "Шлакбаун"
]

SECTIONS = [
    ("ТИР Д ХАЙ ❤️", 1, 5),
    ("ТИР Д МИД 🧡", 6, 12),
    ("ТИР Д ЛОУ 💛", 13, 23),
    ("ТИР Е ХАЙ 💚", 24, 35),
    ("ТИР Е МИД 🩵", 36, 51)
]

logging.basicConfig(level=logging.INFO)

def build_menu_markup():
    keyboard = []
    for i, (title, _, _) in enumerate(SECTIONS):
        keyboard.append([InlineKeyboardButton(title, callback_data=f"section_{i}")])
    keyboard.append([InlineKeyboardButton("📋 Весь список", callback_data="full")])
    return InlineKeyboardMarkup(keyboard)

def build_back_markup():
    return InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Назад", callback_data="menu")]])

def get_section_text(section_idx):
    title, start, end = SECTIONS[section_idx]
    text = f"🏆 <b>{title}</b>\n"
    text += "━━━━━━━━━━━━━━━━━━━━━━\n"
    for idx in range(start - 1, end):
        text += f"{idx + 1}. {PLAYERS[idx]}\n"
    return text

def get_full_text():
    text = "🏆 <b>АКТУАЛЬНЫЙ ТИР ЛИСТ ПО СИЛАМ</b> 🏆\n\n"
    for idx_section, (title, start, end) in enumerate(SECTIONS):
        text += f"━━━━━━━━━━━━━━━━━━━━━━\n"
        text += f"<b>{title}</b>\n"
        for idx in range(start - 1, end):
            text += f"{idx + 1}. {PLAYERS[idx]}\n"
        if idx_section != len(SECTIONS) - 1:
            text += "\n"
    return text

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "🏆 <b>АКТУАЛЬНЫЙ ТИР ЛИСТ ПО СИЛАМ</b> 🏆\n\nВыберите раздел или посмотрите весь список:"
    await update.message.reply_text(
        text,
        parse_mode='HTML',
        reply_markup=build_menu_markup()
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "menu":
        text = "🏆 <b>АКТУАЛЬНЫЙ ТИР ЛИСТ ПО СИЛАМ</b> 🏆\n\nВыберите раздел или посмотрите весь список:"
        await query.edit_message_text(
            text,
            parse_mode='HTML',
            reply_markup=build_menu_markup()
        )
    elif data == "full":
        text = get_full_text()
        await query.edit_message_text(
            text,
            parse_mode='HTML',
            reply_markup=build_back_markup()
        )
    elif data.startswith("section_"):
        section_idx = int(data.split("_")[1])
        text = get_section_text(section_idx)
        await query.edit_message_text(
            text,
            parse_mode='HTML',
            reply_markup=build_back_markup()
        )

def main():
    # Создаём кастомный запрос с увеличенными таймаутами (60 секунд)
    request = HTTPXRequest(
        connect_timeout=60.0,
        read_timeout=60.0,
        write_timeout=60.0,
        pool_timeout=60.0
    )
    app = Application.builder().token(TOKEN).request(request).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    
    # Запускаем с повторными попытками при ошибках
    app.run_polling(poll_interval=1.0, timeout=30, bootstrap_retries=5)

if __name__ == "__main__":
    main()