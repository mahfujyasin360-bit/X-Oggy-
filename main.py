import random
import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

# ===== TOMAR TOKEN EKHANE BOSAO =====
TOKEN = "9239130080:AAFkAfgGaqkOrXAKo5gzpnbclNSzl01gDLo"

# ===== CLASSIC MENU =====
MENU_TEXT = """
╔════════════════════╗
      🤖  OGGY BOT
   👑 BY BOSS YASIN
╚════════════════════╝

┌── 👑 OWNER ──┐
│ /owner - Boss er Pic + Info
└──────────────┘

┌── 🔥 FUN / MOJA ──┐
│ /joke - Hasir Joke
│ /roast - Moja Pocha
│ /love - Love % Check
│ /dice - Dice Khela
│ /truth - Truth Qs
│ /dare - Dare Challenge
└──────────────┘

┌── ℹ️ INFO ──┐
│ /id - Tomar ID
│ /time - Ekhon Time
│ /quote - Best Quote
└──────────────┘

┌── 💬 CHAT ──┐
│ Ja khusi likho
│ Ami reply dimu!
└──────────────┘

⭐ Tip: /start likhle Welcome asbe!
"""

OWNER_TEXT = """
╔════════════════════╗
       👑  THE BOSS
╚════════════════════╝

👤 Nam: Yasin
💎 Status: Creator / Boss
🤖 Bot: OGGY
⭐ Power: Unlimited

> Boss chara keu order diba na!
> Boss is always right! 😎
"""

# ===== /start - WELCOME =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.first_name
    text = f"╔════════════════════╗\n  👋 WELCOME {user.upper()}!\n╚════════════════════╝\n\nAssalamu Alaikum vai! 🫶\n\nAmi OGGY 🤖\nYasin Boss er sobcheye sera bot!\n\nNiche MENU te chap dao 👇"
    keyboard = [
        [InlineKeyboardButton("📋 MENU LIST", callback_data="show_menu")],
        [InlineKeyboardButton("👑 OWNER", callback_data="show_owner")],
        [InlineKeyboardButton("😂 JOKE", callback_data="show_joke")],
        [InlineKeyboardButton("🎲 DICE", callback_data="show_dice")]
    ]
    await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

# ===== /menu =====
async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(MENU_TEXT, parse_mode="Markdown")

# ===== /owner - TOMAR PIC =====
async def owner(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        with open("owner.jpg", "rb") as photo:
            await update.message.reply_photo(photo=photo, caption=OWNER_TEXT, parse_mode="Markdown")
    except:
        await update.message.reply_text(OWNER_TEXT, parse_mode="Markdown")

# ===== FUN =====
async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jokes = [
        "😂 Teacher: Poralekha koro na ken?\nStudent: Sir, phone e charge nai!",
        "😂 Bou: Tumi amare valobaso?\nJamai: Wifi er cheyeo beshi!",
        "😂 Oggy eto smart je, Google o or kache jigges kore!",
        "😂 Amar mathay eto buddhi, calculator o fail!"
    ]
    await update.message.reply_text(random.choice(jokes))

async def roast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    roasts = [
        "😆 Tumi eto slow, WiFi o tomar cheye fast chole!",
        "😆 Tomar buddhi dekhe calculator o lojja pay!",
        "😆 Tumi jokhon hasho, phone er brightness kome jay!"
    ]
    await update.message.reply_text(random.choice(roasts))

async def love(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"❤️ Tomar Love % : {random.randint(60,100)}%\n\nKeu ekjon tomare lukaiya lukaiya valobashe! 😍")

async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_dice(emoji="🎲")

async def truth(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("😏 TRUTH: Jibone kaure lukaiya valo lagse? Sotti koiba kintu!")

async def dare(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("😈 DARE: Ekhon 1 jon re giya bolo 'Ami tomare valobashi' 😂 Screenshot dao!")

# ===== INFO =====
async def id_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🆔 Tomar ID: `{update.effective_user.id}`\n👤 Nam: {update.effective_user.first_name}", parse_mode="Markdown")

async def time_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.datetime.now().strftime("%I:%M %p")
    await update.message.reply_text(f"🕒 Ekhon baje: {now}")

async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    quotes = [
        "✨ Sofol hote hole age har mante shikho.",
        "✨ Boss ra kokhono har mane na! - Yasin",
        "✨ Chesta korlei sob somvob!",
        "✨ Ajker kosto, kalker sofolota!"
    ]
    await update.message.reply_text(random.choice(quotes))

# ===== CHATBOT - JA LIKHBA REPLY DIBO =====
async def chatbot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "hi" in text or "hello" in text or "salam" in text or "assalam" in text:
        await update.message.reply_text("Assalamu Alaikum vai! Kemon acho? 😊 /menu likho!")
    elif "kemon" in text:
        await update.message.reply_text("Ami ekdom bindas asi vai! Tumi kemon acho? 🫶")
    elif "tumi ke" in text or "ke tumi" in text:
        await update.message.reply_text("Ami OGGY! 🤖 Yasin Boss er banano sobcheye sera bot!")
    elif "ki koro" in text:
        await update.message.reply_text("Bosha asi vai, tomar jonno wait kortesi! Tumi ki koro?")
    elif "valobaso" in text or "love" in text:
        await update.message.reply_text("Hmm... Ami to sudhu Boss Yasin re valobashi! 😍")
    elif "bye" in text or "allah hafez" in text:
        await update.message.reply_text("Allah Hafez vai! Abar aiso! 🫶")
    elif "owner" in text or "boss" in text or "yasin" in text:
        await update.message.reply_text("Boss Yasin to Legend! 👑 /owner likho dekhte parba!")
    elif "khabar" in text or "khaiso" in text:
        await update.message.reply_text("Ami to bot vai, ami khaina! Tumi khaiso? 😋")
    else:
        await update.message.reply_text("Bujhlam vai! 😅 Tumi /menu likho, oikhane onek moja ase!")

# ===== BUTTON CLICK =====
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "show_menu":
        await query.message.reply_text(MENU_TEXT, parse_mode="Markdown")
    elif query.data == "show_owner":
        try:
            with open("owner.jpg", "rb") as photo:
                await query.message.reply_photo(photo=photo, caption=OWNER_TEXT, parse_mode="Markdown")
        except:
            await query.message.reply_text(OWNER_TEXT, parse_mode="Markdown")
    elif query.data == "show_joke":
        await query.message.reply_text("😂 Oggy eto smart je, Google o or kache jigges kore!")
    elif query.data == "show_dice":
        await query.message.reply_dice(emoji="🎲")

# ===== BOT START =====
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("menu", menu))
app.add_handler(CommandHandler("help", menu))
app.add_handler(CommandHandler("owner", owner))
app.add_handler(CommandHandler("joke", joke))
app.add_handler(CommandHandler("roast", roast))
app.add_handler(CommandHandler("love", love))
app.add_handler(CommandHandler("dice", dice))
app.add_handler(CommandHandler("truth", truth))
app.add_handler(CommandHandler("dare", dare))
app.add_handler(CommandHandler("id", id_cmd))
app.add_handler(CommandHandler("time", time_cmd))
app.add_handler(CommandHandler("quote", quote))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chatbot))
print("OGGY BOT STARTED...")
app.run_polling()
