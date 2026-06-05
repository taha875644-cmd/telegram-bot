import os
import telebot
from flask import Flask, request
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = '8844962616:AAEFcIUFIODw7LiSPBEAe4sUNpJlbGPk244'  # بعداً اینو بردار بذار تو متغیر محیطی
bot = telebot.TeleBot(TOKEN)
app = Flask(name)

# 🔒 کانال و گروه (همون کد خودته)
CHANNEL_USERNAME = "@hendesenaom"
GROUP_USERNAME = "@hendesenaomamam"

FINAL_MESSAGE = "فایل های ارسالی توسط ربات پاک نمیشود پس نمیخواد که ذخیره هات رو پر کنی اینا همینجا میمونن"
EXTRA_MESSAGE = "🥳 به ربات نعم خوش آمدید :\n\n کانال ما: https://t.me/hendesenaom"

# 📁 فایل‌ها (همون کد خودته)
PDF_MAP = {
    'PDF1-1-11': 'BQACAgQAAxkBAAIBQ2oiwthxj8GSA9W9FBkhcxg2pXRUAAIiIwACoOkZUfI87BgFzWPPOwQ',
    'PDF1-2-11': 'BQACAgQAAxkBAAIBVmoiw8TpcMGhgjIMSdMSQ9BK4LIpAAIkIwACoOkZUQIOOl5mv2XEOwQ',
    'PDF1-3-11': 'BQACAgQAAxkBAAIBYmoixJ3px-FQA9gBumafRBSG9RG3AAIlIwACoOkZUXfHecGEoa6NOwQ'
}

MULTI_PDF_MAP = {
    'PACK1': ['PDF1-1-11', 'PDF1-2-11', 'PDF1-3-11']
}

user_state = {}

# =========================
# 🔍 بررسی عضویت (همون کد خودته - فقط تابع check_membership رو اینجا کپی کن)
# =========================
def check_membership(user_id):
    try:
        channel = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        group = bot.get_chat_member(GROUP_USERNAME, user_id)
        return (
            channel.status in ['member', 'administrator', 'creator'] and
            group.status in ['member', 'administrator', 'creator']
        )
    except Exception as e:
        print("Membership error:", e)
        return False

def require_membership(user_id, chat_id):
    if not check_membership(user_id):
        send_membership_buttons(chat_id)
        return False
    return True

def send_membership_buttons(chat_id):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📢 عضویت کانال", url=f"https://t.me/{CHANNEL_USERNAME.replace('@','')}"))
    markup.add(InlineKeyboardButton("👥 عضویت گروه", url=f"https://t.me/{GROUP_USERNAME.replace('@','')}"))
    markup.add(InlineKeyboardButton("✅ بررسی عضویت", callback_data="check_membership"))
    bot.send_message(chat_id, "❗ برای دریافت فایل باید اول عضو کانال و گروه بشی:", reply_markup=markup)

# =========================
# 🚀 هندلرها (همون کد خودته - فقط تابع‌های start, upload, document, callback رو اینجا کپی کن)
# =========================
# ... تمام هندلرهای قبلی رو اینجا کپی کن ...

# =========================
# 🔧 وب‌هوک (قسمت جدید)
# =========================
WEBHOOK_URL = f"https://your-bot-name.onrender.com/{TOKEN}"  # اسم رباتت رو بذار

@app.route(f'/{TOKEN}', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return '!', 200
    return 'Bad Request', 403

@app.route('/', methods=['GET'])
def index():
    return 'Bot is running!', 200

# =========================
# ▶️ اجرا (قسمت جدید)
# =========================
if name == "main":
    # برای رندر، ترد رو خاموش کن [citation:1]
    bot = telebot.TeleBot(TOKEN, threaded=False)
    
    # حذف وب‌هوک قبلی و تنظیم جدید
    bot.remove_webhook()
    time.sleep(0.5)
    bot.set_webhook(url=WEBHOOK_URL)
    
    # اجرای فلاسک
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)