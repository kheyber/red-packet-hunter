
import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salam! Mən Red Packet Hunter AI 🤖\n\n"
        "Mən Binance Red Packet fürsətlərini izləmək üçün yaradılmışam.\n\n"
        "/search - Axtarış\n"
        "/new - Yeni kodlar\n"
        "/balance - Balans"
    )

async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Red Packet axtarış sistemi hazırlanır. 🔎"
    )

async def new(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hələ yeni təsdiqlənmiş kod tapılmayıb."
    )

async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Topladığın kriptovalyutaları burada izləyəcəyik."
    )

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN tapılmadı!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("search", search))
    app.add_handler(CommandHandler("new", new))
    app.add_handler(CommandHandler("balance", balance))
    app.run_polling()

if __name__ == "__main__":
    main()
