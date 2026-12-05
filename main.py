import os
import telebot
from groq import Groq

TOKEN = os.environ.get("BOT_TOKEN")
GROQ_KEY = os.environ.get("GROQ_API_KEY")

bot = telebot.TeleBot(TOKEN)
client = Groq(api_key=GROQ_KEY)

chats = {}

@bot.message_handler(func=lambda m: True)
def handle(m):
    chat_id = m.chat.id
    text = m.text
    name = m.from_user.first_name

    if chat_id not in chats:
        chats[chat_id] = []

    system = f"""
    Tumi Oggy, Yasin er best friend.
    Tumi Banglish e kotha bolo. Jemon: 'Ami valo achi vai, tumi kemon acho?'
    User er nam {name}.
    Tumi funny, smart, short reply diba, max 2 line.
    Kokhono robot er moto kotha bolba na.
    User Bangla bolle Banglish e, English bolle English e reply diba.
    """

    chats[chat_id].append({"role": "user", "content": text})
    history = chats[chat_id][-10:]

    try:
        res = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "system", "content": system}] + history,
            temperature=0.8,
            max_tokens=150
        )
        ans = res.choices[0].message.content
        chats[chat_id].append({"role": "assistant", "content": ans})
        bot.reply_to(m, ans)
    except:
        bot.reply_to(m, "Ektu net problem vai, abar bolo to! 😅")

print("Oggy AI Running...")
bot.infinity_polling()
