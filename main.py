import os
import random
import datetime
import threading
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Render Web Service ফ্রিতে চালু রাখার লাইগা
app_web = Flask(__name__)

@app_web.route('/')
def home():
    return "Bot is Alive!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app_web.run(host="0.0.0.0", port=port)

threading.Thread(target=run_web, daemon=True).start()

TOKEN = os.environ.get("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalamu Alaikum! 👋 Ami Yasin AI 🤖\n\n"
        "Surur jonno /help likho."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📋 Yasin AI - Help Menu\n\n"
        "/start - Bot suru\n"
        "/help - Ei menu\n"
        "/about - Bot er porichoy\n"
        "/owner - Malik er info\n"
        "/contact - Jogajog\n"
        "/joke - Moja\n"
        "/time - Koyta baje\n"
        "/date - Ajker tarikh"
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ℹ️ About Yasin AI\n\n"
        "🤖 Nam: Yasin AI\n"
        "🎯 Kaj: Kotha bola, Help kora"
    )

async def owner(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👑 Owner Info\n\n"
        "👤 Nam: Yasin\n"
        "⭐ Status: Boss / Creator"
    )

async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📞 Contact Yasin\n\n💬 WhatsApp Available")

async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jokes = [
        "Yasin er bot eto fast, WiFi o lojja peye jay! 😜",
        "Ekdin computer doctor er kache gelo, bollo amar virus hoise! 😂",
        "Oggy bollo: Bot ta amar, Yasin bollo: Na amar! 😅"
    ]
    await update.message.reply_text(random.choice(jokes))

async def time_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.datetime.now().strftime("%I:%M:%S %p")
    await update.message.reply_text(f"Akhon baje: {now} 🕒")

async def date_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    today = datetime.date.today().strftime("%d-%m-%Y")
    await update.message.reply_text(f"Ajker tarikh: {today} 📅")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "hi" in text or "hello" in text or "assalam" in text or "kemon" in text:
        await update.message.reply_text("Assalamu Alaikum vai! 😊 Kemon acho? /help likhe dekho!")
    elif "yasin" in text:
        await update.message.reply_text("Yasin amar owner, amar boss! 👑")
    elif "oggy" in text:
        await update.message.reply_text("Oggy holo Yasin er Bor! 😎 Boss 2 jon!")
    elif "owner" in text:
        await owner(update, context)
    else:
        await update.message.reply_text(f"Tumi bolso: '{update.message.text}'\n\nBujhi nai vai, /help likho! 😊")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("owner", owner))
    app.add_handler(CommandHandler("contact", contact))
    app.add_handler(CommandHandler("joke", joke))
    app.add_handler(CommandHandler("time", time_cmd))
    app.add_handler(CommandHandler("date", date_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
    print("Bot Cholche...")
    app.run_polling()

if __name__ == "__main__":
    main()
