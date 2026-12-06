import os
import random
import datetime
from flask import Flask
import threading
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# --- RENDER PORT ---
app = Flask(__name__)
@app.route('/')
def home():
    return "OGGY BOT is Live!"
def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
threading.Thread(target=run_web).start()

TOKEN = "TUMAR_TOKEN_EKHANE_BOSAO"

MENU_TEXT = """
╔══════════════════╗
    🤖 OGGY BOT
    👑 BY BOSS YASIN
╚══════════════════╝

┌── 👑 OWNER ──┐
│ /owner - Boss er Pic + Info
└─────────────┘

┌── 🔥 FUN ──┐
│ /joke - Joke
│ /love - Love Line
│ /shayari - Shayari
│ /dice - Dice
│ /coin - Toss
└─────────────┘

┌── 💬 CHATBOT ──┐
│ Jekuno kotha likho,
│ Ami ChatGPT er moto ans dimu!
│ Ex: hi, kemon acho, tumi ke,
│ amar mon kharap, joke kow
└─────────────┘

Made by BOSS YASIN ❤️
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Hello {update.effective_user.first_name}! 😻 Ami OGGY BOT!\n\n" + MENU_TEXT)

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(MENU_TEXT)

async def owner(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        with open("owner.jpg", "rb") as photo:
            await update.message.reply_photo(photo=photo, caption="👑 OWNER : BOSS YASIN 🔥\n🤖 BOT : OGGY BOT")
    except:
        await update.message.reply_text("👑 OWNER : BOSS YASIN 🔥\nowner.jpg upload dao!")

async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jokes = ["Prem ar Wifi eki - dure gele signal chole jay! 😂", "Poralekha ar ami - duijon duijonre chini na! 😂", "Single thaka o ekta talent! 😂"]
    await update.message.reply_text(random.choice(jokes))

async def love(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Tumi amar Wifi, tumare sara ami offline! ❤️")

async def shayari(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Chad dekhle mone pore tumare, tumi chara rat ta lage ondhar! 🌙")

async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🎲 Dice: {random.randint(1,6)}")

async def coin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🪙 {random.choice(['Head!', 'Tail!'])}")

# ===== 🤖 CHATGPT ER MOTO CHATBOT =====
async def chatbot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    name = update.effective_user.first_name

    # Nam mone rakha
    if "amar nam" in text:
        nam = text.split("amar nam")[-1].replace("holo","").replace("hoilo","").strip().title()
        if nam:
            context.user_data['nam'] = nam
            await update.message.reply_text(f"Wah {nam} ❤️ Mone rakhlam! Ebar thaki tomare {nam} koiya dakmu!")
            return
    myname = context.user_data.get('nam', name)

    if text in ["hi","hello","hii","hey","salam","assalamualaikum"]:
        reply = f"Hello {myname}! 😻 Kemon acho? Ki korteso? Kuno help lagbo ni?"
    elif "kemon acho" in text or "kemon aso" in text or "how are you" in text:
        reply = f"Ami valo asi {myname}! Tumi kemon acho kow? Mon valo ni? ❤️"
    elif "tumi ke" in text or "who are you" in text:
        reply = f"Ami OGGY BOT! 🤖 BOSS YASIN amare banaise tor lagi. Ami tor bondhu, tumi amare jekuno kisu jigaito paro!"
    elif "mon kharap" in text or "kosto" in text or "sad" in text or "depressed" in text:
        reply = f"Are {myname}, mon kharap koris na. Ami asi to tor loge. Ki oise amare khuliya kow, mon halka oibo. ❤️"
    elif "valobasi" in text or "love you" in text or "i love you" in text:
        reply = f"Aww {myname}, ami o tore onek valobasi! 😘 Tumi amar best friend!"
    elif "joke" in text or "moja" in text or "hasao" in text:
        reply = random.choice(["Sun, Prem ar Wifi eki - dure gele signal chole jay! 😂", "Teacher: Poralekha koro! Ami: Korram to, phone e! 😂"])
    elif "ki koro" in text or "what are you doing" in text:
        reply = f"Tor lagi wait kortesilam {myname}! Tumi ailei vala lage! 😊"
    elif "khaicho" in text or "khaiso" in text:
        reply = "Na re, ami to bot, khaite pari na! Tumi khaiso ni? 😅"
    elif "bye" in text or "good night" in text or "ghumai" in text:
        reply = f"Okay {myname}, vala thakio! Pore abar matim! Good Night! 🌙❤️"
    elif "thank" in text or "dhonnobad" in text:
        reply = "Are mention not! Tumi khushi oilei ami khushi! 😍"
    elif "tumar malik ke" in text or "owner ke" in text:
        reply = "Amar malik hoilo BOSS YASIN! 👑 Sobcheye sera manush!"
    elif "porashuna" in text or "study" in text or "exam" in text:
        reply = "Porashuna koro mon diya! Phone ta ekhtu kom tipio, tailei result vala oibo! Ami dua kormu tor lagi! 📚🔥"
    elif "?" in text:
        reply = f"Vala question korso {myname}! Eita niya ami vabtasi... Amar mone hoy tumi nijeo ans ta jano, khali confirm korteso, thik ni? 😎 Ektu khuliya kow, ami bujhaiya dimu!"
    else:
        reply = f"Bujhsi {myname}! Tumi koila: '{update.message.text}' - Eita niya amar mot hoilo, tumi thik koiso! 😊 Aro khuliya kow, ami ChatGPT er moto bujhaiya dimu! Ar /menu likhle sob command paiba!"

    await update.message.reply_text(reply)

if __name__ == "__main__":
    app_bot = ApplicationBuilder().token(TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(CommandHandler("menu", menu))
    app_bot.add_handler(CommandHandler("owner", owner))
    app_bot.add_handler(CommandHandler("joke", joke))
    app_bot.add_handler(CommandHandler("love", love))
    app_bot.add_handler(CommandHandler("shayari", shayari))
    app_bot.add_handler(CommandHandler("dice", dice))
    app_bot.add_handler(CommandHandler("coin", coin))
    # Chatbot sobar sheshe - jekuno lekha aile o dhorbo
    app_bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chatbot))
    print("OGGY BOT cholte se...")
    app_bot.run_polling()
