from flask import Flask
import threading
import os
import logging
import random
import time
import json
import asyncio
import html
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ChatPermissions, ChatMember
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes, ChatMemberHandler
from telegram.constants import ParseMode
from datetime import datetime, timedelta

app_web = Flask(__name__)
@app_web.route('/')
def home():
    return "Bot is Alive!"
def run_web():
    app_web.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
threading.Thread(target=run_web, daemon=True).start()

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 7256307183
DATA_FILE = "data.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {"users": {}, "warnings": {}, "chats": {}, "welcome": {}, "goodbye": {}, "rules": {}, "locks": {}, "notes": {}}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

DATA = load_data()

def get_user(user_id, username="Unknown"):
    uid = str(user_id)
    if uid not in DATA["users"]:
        DATA["users"][uid] = {"username": username, "xp": 0, "level": 1, "messages": 0, "coins": 0}
        save_data(DATA)
    return DATA["users"][uid]

def is_admin(update: Update):
    if not update.effective_user:
        return False
    return update.effective_user.id == ADMIN_ID

async def check_spam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.effective_message or not update.effective_user:
        return False
    user = update.effective_user
    chat = update.effective_chat
    if chat.type == "private":
        return False
    locks = DATA.get("locks", {}).get(str(chat.id), {})
    if locks.get("all") and not is_admin(update):
        try:
            await update.effective_message.delete()
        except:
                    pass
