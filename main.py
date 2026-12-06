cat > main.py << 'EOF'
import os, random, logging, requests, time, json
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from flask import Flask
import threading

logging.basicConfig(level=logging.INFO)
TOKEN = os.environ.get("TOKEN")
GROQ_KEY = os.environ.get("GROQ_API_KEY")

MODE = "public"
VERSION = "1.1.1"
START_TIME = time.time()

app_flask = Flask(__name__)
@app_flask.route('/')
def home(): return "OGGY BOT LIVE - SUCCESS"
def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app_flask.run(host="0.0.0.0", port=port)

def get_uptime():
    sec = int(time.time() - START_TIME)
    h = sec // 3600
    m = (sec % 3600) // 60
    s = sec % 60
    return f"{h}h {m}m {s}s"

def header():
    return f"⚙️ MODE : {MODE}\n⏰ UPTIME : {get_uptime()}\nVERSION : {VERSION}"

def main_menu():
    kb = [
        [KeyboardButton("🤖 AI Chat"), KeyboardButton("📋 Menu")],
        [KeyboardButton("😂 Joke"), KeyboardButton("❤️ Shayari")],
        [KeyboardButton("🎲 Luck"), KeyboardButton("💡 Idea")],
        [KeyboardButton("📖 Quote"), KeyboardButton("🎯 Motivation")],
        [KeyboardButton("⏰ Time"), KeyboardButton("🆔 Amar ID")],
        [KeyboardButton("🌦️ Weather"), KeyboardButton("🏓 Ping")],
        [KeyboardButton("ℹ️ Info"), KeyboardButton("🆘 Help")]
    ]
    return ReplyKeyboardMarkup(kb, resize_keyboard=True)

def inline_menu():
    kb = [
        [InlineKeyboardButton("🤖 AI Chat", callback_data="ai"), InlineKeyboardButton("📋 Menu", callback_data="menu")],
        [InlineKeyboardButton("😂 Joke", callback_data="joke"), InlineKeyboardButton("❤️ Shayari", callback_data="shayari")],
        [InlineKeyboardButton("🎲 Luck", callback_data="luck"), InlineKeyboardButton("💡 Idea", callback_data="idea")],
        [InlineKeyboardButton("📖 Quote", callback_data="quote"), InlineKeyboardButton("🎯 Motivation", callback_data="motivation")],
        [InlineKeyboardButton("⏰ Time", callback_data="time"), InlineKeyboardButton("🆔 ID", callback_data="id")],
        [InlineKeyboardButton("🌦️ Weather", callback_data="weather"), InlineKeyboardButton("🏓 Ping", callback_data="ping")],
        [InlineKeyboardButton("ℹ️ Info", callback_data="info"), InlineKeyboardButton("🆘 Help", callback_data="help")]
    ]
    return InlineKeyboardMarkup(kb)

def ask_ai(q):
    if not GROQ_KEY:
        return "Vai, Render e GROQ_API_KEY boshao, tarpor ami ChatGPT er moto bujha uttor dimu!"
    try:
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"}
        data = {"model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": "Tumi OGGY BOT, ChatGPT er moto smart. Tumi Bangla + Sylheti mix e bondhur moto moja koira, sundor koira, choto koira bujhaiya uttor daw. Sob prosner uttor daw - poralekha, coding, golpo, motivation, joke, sob. Emoji use koro."},
                    {"role": "user", "content": q}
                ], "temperature": 0.7, "max_tokens": 800}
        r = requests.post(url, headers=headers, json=data, timeout=30)
        return r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"AI Error: {e}")
        return "Ektu problem oise vai, abar jikao! 😅"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "╔══════════════════╗\n"
        "     🔥 OGGY BOT 🔥\n"
        "   ChatGPT Style AI\n"
        "╚══════════════════╝\n\n"
        f"{header()}\n\n"
        "Assalamualaikum vai! ❤️\n"
        "Ami ekhon ChatGPT er moto!\n"
        "Jekunu kisu jikao -\n"
        "Poralekha, Coding, Golpo, Prem, Business, sob!\n\n"
        "👇 Niche Menu theke tip dao 👇",
        reply_markup=main_menu()
    )
    await update.message.reply_text("✨ **SUNDOR MENU** ✨\nTip dao kunta lagbo:", reply_markup=inline_menu())

async def menu_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"📋 **OGGY MEGA MENU** 📋\n\n{header()}\n\n"
        "━━━━━━━━━━━━━━\n"
        "🤖 AI Chat - Jekunu Prosno\n"
        "😂 /joke - Moja Joke\n"
        "❤️ /shayari - Shayari\n"
        "🎲 /luck - Ajker Luck\n"
        "💡 /idea - Notun Idea\n"
        "📖 /quote - Sundor Quote\n"
        "🎯 /motivation - Motivation\n"
        "⏰ /time - Somoy\n"
        "🆔 /id - Tomar ID\n"
        "🌦️ /weather - Weather\n"
        "🏓 /ping - Bot Live ni?\n"
        "ℹ️ /info - Bot Info\n"
        "🆘 /help - Help\n"
        "━━━━━━━━━━━━━━\n"
        "Sorasori prosno lekhlei AI uttor dibo!",
        reply_markup=inline_menu()
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🆘 **HELP**\n\n{header()}\n\nBot use korte:\n1. Menu theke tip dao\n2. Ba sorasori prosno lekho\nJemon: `Amar mon kharap kita kortam?`\n`Python kita?`\n`Ekta golpo kow`", reply_markup=inline_menu())

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🏓 **Pong!**\nBot ekdom LIVE ase! 🔥\nSpeed: Super Fast!\n\n{header()}")
async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"ℹ️ **OGGY BOT INFO**\n\n{header()}\n🤖 Brain: ChatGPT Style AI\n📍 Server: Render 24/7\n🔥 Status: Active\n💪 Power: Full", reply_markup=inline_menu())
async def id_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.effective_user
    await update.message.reply_text(f"🆔 **Tomar ID**\n\nID: `{u.id}`\nNam: {u.first_name}\nUsername: @{u.username if u.username else 'Nai'}\n\n{header()}")
async def time_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"⏰ **Ekhon Baje:** {datetime.now().strftime('%I:%M %p')}\n📅 Tarikh: {datetime.now().strftime('%d-%m-%Y')}\n\n{header()}")
async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jokes = [
        "Teacher: Fail khene?\nStudent: Sir apne koisla fail oileo manush owa jay! 😂",
        "Oggy diet o, Cockroach e biryani khailo! 😂",
        "Bondhu: Tor phone e charge nai?\nAmi: Ase, kintu tor loge matitam na! 😂",
        "Exam e eto lekhsi, sir e koin - Eta kita lekhsos! 😂",
        "Ami: Ammu, ami boro oiya ki oimu?\nAmmu: Age ghum theke uth! 😂"
    ]
    await update.message.reply_text(f"😂 **JOKE**\n\n{random.choice(jokes)}\n\n{header()}")
async def shayari(update: Update, context: ContextTypes.DEFAULT_TYPE):
    sh = ["Mon kharap korio na vai, OGGY ase to! ❤️","Rat joto garo oy, sokal toto kache! 🌙","Haso vai, hasle mon bala thake! 😊","Jibon ekta khela, hasi mukhe khelte oy! 🔥","Tumi ekla na, ami asi tomar loge! ❤️"]
    await update.message.reply_text(f"❤️ **SHAYARI**\n\n{random.choice(sh)}\n\n{header()}")
async def luck(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🎲 **Ajker Luck:** {random.randint(70,99)}%\nAjke tomar din bala jaibo vai! 🔥\n\n{header()}")
async def idea(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ideas = ["Ajke ekta notun skill shikho!","Ekta video banao, viral oite pare! 🔥","Bondhure call deo, mon bala oibo!","Ajke 10 min hatio, matha fresh oibo!","Ekta diary lekho, mon halka oibo!"]
    await update.message.reply_text(f"💡 **IDEA**\n\n{random.choice(ideas)}\n\n{header()}")
async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    qs = ["Chesta korle sob somvob! 🔥","Har manba na, jitba ekdin! 💪","Ajke kosto, kalke sukh! ❤️","Shopno dekho, puron koro! ✨","Tumi parba, bissas rakho! 🙌"]
    await update.message.reply_text(f"📖 **QUOTE**\n\n{random.choice(qs)}\n\n{header()}")
async def motivation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🎯 **MOTIVATION**\n\nTumi parba vai! Har manar manush tumi na!\nUtho, chesta koro, jitba!\nAjke chesta korle kalke fol paiba! 🔥💪\n\n{header()}")
async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🌦️ **Weather**\n\nCity lekho, jemon:\n`weather Sylhet`\n`weather Dhaka`\nAmi AI diya koiya dimu!")

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    d = q.data
    mp = {"joke": joke, "shayari": shayari, "luck": luck, "idea": idea, "quote": quote, "motivation": motivation, "time": time_cmd, "id": id_cmd, "ping": ping, "info": info, "help": help_cmd, "menu": menu_cmd}
    if d == "ai": await q.message.reply_text("Hoo vai jikao! Jekunu prosno lekho, ami ChatGPT er moto uttor dimu! 🤖")
    elif d == "weather": await q.message.reply_text("🌦️ Lekho: weather Sylhet")
    elif d in mp: await q.message.reply_text("Menu tip diso! 👇")
    else: await q.message.reply_text("Menu theke tip diso!")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    txt = update.message.text
    mp = {"😂 Joke": joke, "❤️ Shayari": shayari, "🎲 Luck": luck, "💡 Idea": idea, "📖 Quote": quote, "🎯 Motivation": motivation, "⏰ Time": time_cmd, "🆔 Amar ID": id_cmd, "🌦️ Weather": weather, "🏓 Ping": ping, "ℹ️ Info": info, "🆘 Help": help_cmd, "📋 Menu": menu_cmd}
    if txt in mp: return await mp[txt](update, context)
    if txt == "🤖 AI Chat": return await update.message.reply_text("Hoo vai jikao! Jekunu prosno lekho! 🤖 ChatGPT er moto uttor dimu!")
    if txt.lower().startswith("weather"):
        city = txt.replace("weather", "").strip() or "Sylhet"
        await update.message.reply_text("Weather dektasi... 🌦️")
        return await update.message.reply_text(ask_ai(f"{city} er ajker weather kemon hobe Banglay sundor koira kow?"))
    await update.message.reply_text("Bhabtesi vai... 🤔💭")
    ans = ask_ai(txt)
    await update.message.reply_text(f"{ans}\n\n━━━━━━━━━━\n{header()}")

async def main():
    threading.Thread(target=run_flask, daemon=True).start()
    print("OGGY MEGA BOT START...")
    app = ApplicationBuilder().token(TOKEN).build()
    for cmd, fn in [("start",start),("menu",menu_cmd),("help",help_cmd),("ping",ping),("info",info),("id",id_cmd),("time",time_cmd),("joke",joke),("shayari",shayari),("luck",luck),("idea",idea),("weather",weather),("quote",quote),("motivation",motivation)]:
        app.add_handler(CommandHandler(cmd, fn))
    app.add_handler(CallbackQueryHandler(button_click))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    await app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
EOF
