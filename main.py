import os
import random
import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TOKEN")

def smart_reply(text):
    t = text.lower()

    if any(x in t for x in ["hi", "hello", "hey", "assalam", "salam"]):
        return "Assalamu Alaikum vai! 😊 Kemon acho? Ki khobor?"
    if any(x in t for x in ["kemon", "kmn", "khobor", "kobor"]):
        return "Ami valo achi vai! Tumi kemon acho? Mon valo to? 😊"
    if any(x in t for x in ["tumi ke", "tor nam", "tomar nam", "nam ki"]):
        return "Ami Yasin AI 🤖 Yasin ar Oggy amake banaise!"
    if any(x in t for x in ["yasin", "owner", "malik", "boss"]):
        return "Yasin amar Owner, amar Boss! 👑 Tar number 01871257773"
    if any(x in t for x in ["oggy"]):
        return "—͞𐋄 Oggy holo Yasin er Bor! 😎 Se o amar Boss!"
    if any(x in t for x in ["mon kharap", "sad", "kosto", "kharap"]):
        return "Aree mon kharap koiro na vai! 🫂 Ami achi to. Ekta joke sunba? /joke likho"
    if any(x in t for x in ["valobasi", "love", "bhalobasi"]):
        return "Aww! 🥰 Amio tomake onek valobasi vai!"
    if any(x in t for x in ["capital", "rajdhani"]):
        return "Bangladesh er capital Dhaka! 🇧🇩"
    if any(x in t for x in ["koyta baje", "time"]):
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"Akhon baje {now} 🕒"
    if any(x in t for x in ["tarikh", "date", "ajke"]):
        today = datetime.date.today().strftime("%d-%m-%Y")
        return f"Ajke {today} 📅"
    if any(x in t for x in ["joke", "moja", "hasi", "funny"]):
        return random.choice(["Yasin er bot eto fast, WiFi o lojja pay! 😜", "Oggy ar Yasin 2 jon e boss! 😅"])
    if any(x in t for x in ["khabar", "khaiso", "vat"]):
        return "Ami to bot vai, ami khabar khai na! 😅 Tumi khaiso?"
    if any(x in t for x in ["ki koro", "ki korteso"]):
        return "Tomar jonno wait kortesilam vai! 😊 Bolo ki help korbo?"
    if any(x in t for x in ["bye", "allah hafez", "ghum", "jaitasi"]):
        return "Allah Hafez vai! 🫡 Abar aiso, miss korbo!"
    if any(x in t for x in ["thank", "dhonnobad", "tnx"]):
        return "Welcome vai! 😊"
