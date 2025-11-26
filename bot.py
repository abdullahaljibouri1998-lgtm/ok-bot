# الملفات الجاهزة لتشغيل بوت TikTok Downloader مجاناً على Render

# 1️⃣ ملف الكود: bot.py
import telebot
import requests
import time
import json
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "8342913945:AAFxGtuUikGRNgy7LbWPlXya_H046wIzmUI"
CHANNEL_ID = -1001756040980
DATA_FILE = "users.json"
bot = telebot.TeleBot(BOT_TOKEN)

try:
    with open(DATA_FILE, "r") as f:
        users = json.load(f)
except:
    users = {}

def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)

def is_subscribed(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        return member.status in ["member", "creator", "administrator"]
    except:
        return False

flood_gap = 5
last_use = {}

def can_use(user_id):
    now = time.time()
    if user_id not in last_use or now - last_use[user_id] >= flood_gap:
        last_use[user_id] = now
        return True
    return False

def main_buttons():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("🔁 تحميل فيديو جديد", callback_data="new"))
    kb.add(InlineKeyboardButton("📢 قناة البوت", url="https://t.me/AbdullahAL-wardi"))
    kb.add(InlineKeyboardButton("👥 مشاركة البوت", url="https://t.me/share/url?url=https://t.me/Downloader_ab7jr_bot"))
    return kb

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    if str(user_id) not in users:
        users[str(user_id)] = {"downloads": 0}
        save_data()

    if not is_subscribed(user_id):
        bot.send_message(message.chat.id, "🚫 يجب الاشتراك بالقناتنا قبل استخدام البوت:\nhttps://t.me/AbdullahAL-wardi\n\nبعد الاشتراك اضغط /start")
        return

    bot.send_message(message.chat.id, "🎉 **أهلاً بك في بوت تحميل تيك توك بدون علامة مائية!**\n\n✔ يدعم الفيديو بدون علامة مائية\n✔ سريع وخفيف\n✔ بدون حقوق\n\nأرسل رابط تيك توك الآن 👇", reply_markup=main_buttons(), parse_mode="Markdown")

@bot.message_handler(func=lambda msg: True)
def download_tiktok(message):
    user_id = message.from_user.id
    url = message.text.strip()
    if not is_subscribed(user_id):
        bot.send_message(message.chat.id, "🚫 اشترك أولاً ثم حاول مجدداً.")
        return
    if not can_use(user_id):
        bot.send_message(message.chat.id, "⏳ انتظر ثواني قبل طلب جديد.")
        return
    if "tiktok.com" not in url:
        bot.send_message(message.chat.id, "❌ فقط روابط تيك توك مسموحة.")
        return

    bot.send_message(message.chat.id, "⏳ جاري التحميل بدون علامة مائية...")
    api = f"https://api.piapi.xyz/tiktok?url={url}"

    try:
        res = requests.get(api).json()
        if res.get("status") != "success":
            bot.send_message(message.chat.id, "❌ الرابط غير صالح.")
            return
        video_url = res["video"]
        users[str(user_id)]["downloads"] += 1
        save_data()
        bot.send_video(message.chat.id, video_url, reply_markup=main_buttons())
    except:
        bot.send_message(message.chat.id, "❌ حدث خطأ أثناء التحميل.")

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "new":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "📥 أرسل رابط تيك توك لتحميله بدون علامة مائية:")

bot.polling()
