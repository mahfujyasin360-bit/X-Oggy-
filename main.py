import os
import threading
from flask import Flask

# Flask App - Render এর জন্য
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is Running!"

# Telegram Bot
try:
    import telebot
    BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
    bot = telebot.TeleBot(BOT_TOKEN) if BOT_TOKEN else None

    if bot:
        @bot.message_handler(commands=['start'])
        def start(message):
            bot.reply_to(message, "Hello! Bot is Live ✅")

        @bot.message_handler(func=lambda message: True)
        def reply_all(message):
            bot.reply_to(message, "Message received ✅")

    def run_bot():
        if bot:
            try:
                bot.infinity_polling()
            except Exception:
                pass

except Exception:
    bot = None
    def run_bot():
        pass

if __name__ == "__main__":
    t = threading.Thread(target=run_bot)
    t.start()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, use_reloader=False)
