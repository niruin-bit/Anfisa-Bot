import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from dotenv import load_dotenv
import os
from flask import Flask
from threading import Thread

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

keyboard = [
    ["Старт", "Инфо", "Связь"]
]
markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

WELCOME_MESSAGE = (
    "Ко мне в кабинет и без стука? Давай знакомиться. Я Анфиса Заголовкина — секретарь, редактор и тот, кто "
    "прожаривает новости до хрустящей корочки.\n\n"
    "Отправь в меня все свои самые свежие новости одним сообщением, а я это всё обязательно донесу до наших ведущих."
)

NEWS_RECEIVED_MESSAGE = (
    "Ого, такого большого конверта я ещё не видела. Ваши новости будут переданы нашим ведущим в ближайшее время."
)

INFO_MESSAGE = (
    "Анфиса Заголовкина — наш бессменный редактор, кто ночью и днём стоит на страже всех самых свежих новостей с "
    "арбитражных полей. Тот, кто готов грудью лечь на амбразуру с реджектами и банами."
)

CONTACT_MESSAGE = (
    "Связь с редакцией:\n"
    "@YuSilence\n"
    "@petyasoo"
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME_MESSAGE, reply_markup=markup)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "старт" in text:
        await start(update, context)
    elif "инфо" in text:
        await update.message.reply_text(INFO_MESSAGE)
    elif "связь" in text:
        await update.message.reply_text(CONTACT_MESSAGE)
    else:
        await context.bot.send_message(chat_id=CHAT_ID,
