import telebot
import os
from flask import Flask
import threading

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is Live!"

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "Hello! Ami tomar Bot 🤖\nKemon acho? Likhe dekho!")

@bot.message_handler(func=lambda m: True)
def reply(m):
    text = m.text.lower()

    if "kemon acho" in text or "kemon" in text or "kmn" in text:
        bot.reply_to(m, "Ami valo achi vai! 😊 Tumi kemon acho?")
    elif "valai" in text or "valo" in text or "bhalo" in text:
        bot.reply_to(m, "Shune khushi holam! ❤️ Ar ki khobor?")
    elif "hi" in text or "hello" in text or "hey" in text:
        bot.reply_to(m, "Hello hello! Ki khobor? 😎")
    elif "ke tumi" in text or "tumi ke" in text:
        bot.reply_to(m, "Ami tomar personal Bot, Meta AI diye banano! 🤖")
    elif "love" in text or "valobashi" in text:
        bot.reply_to(m, "Aww! Love you too vai! 😍")
    elif "bye" in text:
        bot.reply_to(m, "Bye bye! Abar asho kintu! 👋")
    else:
        bot.reply_to(m, f"Tumi bolso: {m.text}\nAmi bujhchi, ar kichu bolo! 😉")

def run_bot():
    bot.infinity_polling()

threading.Thread(target=run_bot).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
