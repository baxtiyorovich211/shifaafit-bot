import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import sqlite3
from datetime import datetime
import time

TOKEN = "8859620446:AAFNSRo9RDHwQnErSwNdq_8ujM5rebFlIzQ"
ADMINS = [6814831560, 8063154484]
bot = telebot.TeleBot(TOKEN)

conn = sqlite3.connect('shifaafit.db', check_same_thread=False)
db = conn.cursor()

db.execute('''CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE,
    name TEXT, age INTEGER, phone TEXT,
    tariff TEXT, price INTEGER, date TEXT,
    language TEXT
)''')

db.execute('''CREATE TABLE IF NOT EXISTS tariffs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE, price INTEGER,
    description TEXT, features TEXT
)''')

db.execute('''CREATE TABLE IF NOT EXISTS social (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    platform TEXT UNIQUE, url TEXT
)''')

conn.commit()

try:
    db.execute("ALTER TABLE users ADD COLUMN language TEXT")
    conn.commit()
except:
    pass

# ============================================
# TILLAR
# ============================================

LANG = {
    "uz": {
        "welcome": "🏋️‍♀️ *Shifaafit Ladies Club*\n\n🌸 Ayollar uchun maxsus takliflar!\n💪 Sog'lom tana • Chiroyli qomat\n\n👇 Ro'yxatdan o'ting va o'zingizga mos tarifni tanlang!",
        "admin_welcome": "👋 Salom Admin!\n\nQanday rejimda davom etmoqchisiz?",
        "admin": "👑 Admin panel",
        "admin_btn": "👑 Admin sifatida",
        "user_btn": "👤 Foydalanuvchi sifatida",
        "register": "📝 Ro'yxatdan o'tish",
        "tariffs": "📋 Tariflar",
        "contact": "📞 Aloqa",
        "my_info": "ℹ️ Mening ma'lumotlarim",
        "ask_name": "✏️ Ismingizni kiriting:",
        "ask_age": "🎂 Yoshingizni kiriting:",
        "ask_phone": "📱 Telefon raqamingizni kiriting (+998901234567):",
        "name_short": "❌ Ism juda qisqa! Qayta kiriting:",
        "age_invalid": "❌ 10-100 oralig'ida kiriting:",
        "age_number": "❌ Faqat raqam kiriting:",
        "phone_invalid": "❌ +998XXXXXXXXX formatida kiriting:",
        "registered": "✅ *Ro'yxatdan o'tdingiz!*\n\n👤 *Ism:* {}\n🎂 *Yosh:* {}\n📱 *Telefon:* {}\n\n🌸 O'zingizga mos tarifni tanlang 👇",
        "already_registered": "✅ *Siz ro'yxatdan o'tgansiz!*\n\n👤 *Ism:* {}\n🎂 *Yosh:* {}\n📱 *Telefon:* {}\n📌 *Tarif:* {}\n💰 *Narx:* {} so'm",
        "re_register": "🔄 Qayta ro'yxat",
        "back": "⬅️ Orqaga",
        "tariff_selected": "✅ *{} tanlandi!*\n\n💰 To'lov: {} so'm\n\n🌸 O'zingizga g'amxo'rlik qiling!\n💪 Sog'lom tana • Chiroyli qomat\n\n📞 Tez orada siz bilan bog'lanamiz!",
        "tariff_not_found": "❌ Tarif topilmadi!",
        "register_first": "❌ Avval ro'yxatdan o'ting! /start",
        "my_info_text": "👤 *Sizning ma'lumotlaringiz*\n\n👤 *Ism:* {}\n🎂 *Yosh:* {}\n📱 *Telefon:* {}\n📌 *Tarif:* {}\n💰 *Narx:* {} so'm\n📅 *Sana:* {}",
        "not_registered": "❌ Ro'yxatdan o'tmagansiz! /start",
        "contact_text": "📞 *Aloqa ma'lumotlari*\n\n📱 *Telefon:* +998959508878\n💬 *Telegram:* {}\n📸 *Instagram:* {}\n📍 *Manzil:* {}\n\n🌸 Sog'lom tana • Chiroyli qomat",
        "users_list": "📊 *Mijozlar ro'yxati*\n\n",
        "no_users": "📊 Hozircha mijozlar yo'q",
        "total_users": "📌 *Jami:* {} ta (oxirgi 20 tasi)",
        "stats": "📈 *Statistika*\n\n👥 *Jami mijozlar:* {} ta\n💰 *Jami daromad:* {} so'm\n\n📊 *Tariflar bo'yicha:*\n",
        "no_tariff_stats": "   • Hali tarif tanlanmagan",
        "tariffs_title": "🌸 *AYOLLAR UCHUN MAXSUS TAKLIFLAR*\n\n",
        "footer": "🌸 *O'zingizga g'amxo'rlik qiling!*\n💪 Sog'lom tana • Chiroyli qomat",
        "broadcast": "✏️ Xabar matnini kiriting:",
        "broadcast_sending": "📨 Yuborilmoqda... Jami: {} ta",
        "broadcast_done": "✅ *Tayyor!*\n\n✅ Yuborildi: {}\n❌ Yuborilmadi: {}",
        "unknown": "❌ Tushunarsiz buyruq!\n/start - Bosh menyu",
        "tariff_manage": "💰 *Tariflarni boshqarish*",
        "add_tariff": "➕ Yangi tarif",
        "add_tariff_format": "➕ Format: Nom|Narx|Tavsif|Xususiyat1|Xususiyat2|...",
        "tariff_added": "✅ {} qo'shildi!",
        "tariff_deleted": "✅ O'chirildi!",
        "social_manage": "🔗 *Ijtimoiy tarmoqlar*\n\n💬 Telegram: {}\n📸 Instagram: {}\n📍 Lokatsiya: {}",
        "edit_social": "✏️ Yangi {} URL:",
        "social_updated": "✅ {} yangilandi!",
        "choose_language": "🌐 *Tilni tanlang / Выберите язык*",
        "lang_changed": "✅ Til o'zgartirildi!",
        "change_lang": "🌐 Tilni o'zgartirish",
        "tariff_list": [
            {
                "name": "STANDART TARIF",
                "price": 570000,
                "desc": "12 ta fitness darsi\nYaponiyadan keltirilgan BADlar\nVazn nazorati",
                "features": ["12 ta fitness darsi", "Yaponiyadan keltirilgan BADlar", "Vazn nazorati"]
            },
            {
                "name": "PREMIUM TARIF",
                "price": 770000,
                "desc": "27 ta fitness darsi\nYaponiyadan keltirilgan BADlar\nVazn nazorati",
                "features": ["27 ta fitness darsi", "Yaponiyadan keltirilgan BADlar", "Vazn nazorati"]
            },
            {
                "name": "VIP YILLIK OBUNA",
                "price": 7000000,
                "desc": "Haftasiga 3 ta fitness mashg'uloti\n10 kunlik detoks kapelnitsa\n10 kunlik umumiy massaj\nVazn nazorati",
                "features": ["Haftasiga 3 ta fitness mashg'uloti", "10 kunlik detoks kapelnitsa", "10 kunlik umumiy massaj", "Vazn nazorati"]
            }
        ]
    },
    "ru": {
        "welcome": "🏋️‍♀️ *Shifaafit Ladies Club*\n\n🌸 Специальные предложения для женщин!\n💪 Здоровое тело • Красивая фигура\n\n👇 Зарегистрируйтесь и выберите подходящий тариф!",
        "admin_welcome": "👋 Здравствуйте, Админ!\n\nВ каком режиме продолжить?",
        "admin": "👑 Админ панель",
        "admin_btn": "👑 Как администратор",
        "user_btn": "👤 Как пользователь",
        "register": "📝 Регистрация",
        "tariffs": "📋 Тарифы",
        "contact": "📞 Контакты",
        "my_info": "ℹ️ Мои данные",
        "ask_name": "✏️ Введите ваше имя:",
        "ask_age": "🎂 Введите ваш возраст:",
        "ask_phone": "📱 Введите номер телефона (+998901234567):",
        "name_short": "❌ Имя слишком короткое! Введите снова:",
        "age_invalid": "❌ Введите от 10 до 100:",
        "age_number": "❌ Введите только число:",
        "phone_invalid": "❌ Введите в формате +998XXXXXXXXX:",
        "registered": "✅ *Вы зарегистрированы!*\n\n👤 *Имя:* {}\n🎂 *Возраст:* {}\n📱 *Телефон:* {}\n\n🌸 Выберите подходящий тариф 👇",
        "already_registered": "✅ *Вы уже зарегистрированы!*\n\n👤 *Имя:* {}\n🎂 *Возраст:* {}\n📱 *Телефон:* {}\n📌 *Тариф:* {}\n💰 *Цена:* {} so'm",
        "re_register": "🔄 Повторная регистрация",
        "back": "⬅️ Назад",
        "tariff_selected": "✅ *{} выбран!*\n\n💰 Оплата: {} so'm\n\n🌸 Заботьтесь о себе!\n💪 Здоровое тело • Красивая фигура\n\n📞 Скоро с вами свяжемся!",
        "tariff_not_found": "❌ Тариф не найден!",
        "register_first": "❌ Сначала зарегистрируйтесь! /start",
        "my_info_text": "👤 *Ваши данные*\n\n👤 *Имя:* {}\n🎂 *Возраст:* {}\n📱 *Телефон:* {}\n📌 *Тариф:* {}\n💰 *Цена:* {} so'm\n📅 *Дата:* {}",
        "not_registered": "❌ Вы не зарегистрированы! /start",
        "contact_text": "📞 *Контактная информация*\n\n📱 *Телефон:* +998959508878\n💬 *Telegram:* {}\n📸 *Instagram:* {}\n📍 *Адрес:* {}\n\n🌸 Здоровое тело • Красивая фигура",
        "users_list": "📊 *Список клиентов*\n\n",
        "no_users": "📊 Пока нет клиентов",
        "total_users": "📌 *Всего:* {} (последние 20)",
        "stats": "📈 *Статистика*\n\n👥 *Всего клиентов:* {} \n💰 *Общий доход:* {} so'm\n\n📊 *По тарифам:*\n",
        "no_tariff_stats": "   • Тарифы не выбраны",
        "tariffs_title": "🌸 *СПЕЦИАЛЬНЫЕ ПРЕДЛОЖЕНИЯ ДЛЯ ЖЕНЩИН*\n\n",
        "footer": "🌸 *Заботьтесь о себе!*\n💪 Здоровое тело • Красивая фигура",
        "broadcast": "✏️ Введите текст сообщения:",
        "broadcast_sending": "📨 Отправляется... Всего: {}",
        "broadcast_done": "✅ *Готово!*\n\n✅ Отправлено: {}\n❌ Не отправлено: {}",
        "unknown": "❌ Непонятная команда!\n/start - Главное меню",
        "tariff_manage": "💰 *Управление тарифами*",
        "add_tariff": "➕ Новый тариф",
        "add_tariff_format": "➕ Формат: Название|Цена|Описание|Особенность1|Особенность2|...",
        "tariff_added": "✅ {} добавлен!",
        "tariff_deleted": "✅ Удален!",
        "social_manage": "🔗 *Социальные сети*\n\n💬 Telegram: {}\n📸 Instagram: {}\n📍 Локация: {}",
        "edit_social": "✏️ Новый {} URL:",
        "social_updated": "✅ {} обновлен!",
        "choose_language": "🌐 *Выберите язык / Tilni tanlang*",
        "lang_changed": "✅ Язык изменен!",
        "change_lang": "🌐 Изменить язык",
        "tariff_list": [
            {
                "name": "СТАНДАРТНЫЙ ТАРИФ",
                "price": 570000,
                "desc": "12 фитнес-занятий\nБАДы, привезённые из Японии\nКонтроль веса",
                "features": ["12 фитнес-занятий", "БАДы, привезённые из Японии", "Контроль веса"]
            },
            {
                "name": "ПРЕМИУМ ТАРИФ",
                "price": 770000,
                "desc": "27 фитнес-занятий\nБАДы, привезённые из Японии\nКонтроль веса",
                "features": ["27 фитнес-занятий", "БАДы, привезённые из Японии", "Контроль веса"]
            },
            {
                "name": "VIP ГОДОВАЯ ПОДПИСКА",
                "price": 7000000,
                "desc": "3 фитнес-занятия в неделю\n10-дневный курс детокс-капельниц\n10-дневный курс общего массажа\nКонтроль веса",
                "features": ["3 фитнес-занятия в неделю", "10-дневный курс детокс-капельниц", "10-дневный курс общего массажа", "Контроль веса"]
            }
        ]
    }
}

def get_lang(user_id):
    try:
        db.execute("SELECT language FROM users WHERE user_id=?", (user_id,))
        result = db.fetchone()
        if result and result[0]:
            return result[0]
    except:
        pass
    return "uz"

def get_text_by_lang(lang, key):
    return LANG.get(lang, LANG["uz"]).get(key, key)

def get_tariff_list(lang):
    return LANG.get(lang, LANG["uz"]).get("tariff_list", [])

def fmt_price(p):
    return f"{p:,}".replace(",", " ") if p else "0"

def send_admins(text):
    for a in ADMINS:
        try: bot.send_message(a, text, parse_mode="Markdown")
        except: pass

def get_user(uid):
    db.execute("SELECT * FROM users WHERE user_id=?", (uid,))
    return db.fetchone()

def exists(uid):
    db.execute("SELECT user_id FROM users WHERE user_id=?", (uid,))
    return db.fetchone() is not None

def get_tariffs():
    db.execute("SELECT * FROM tariffs ORDER BY id")
    return db.fetchall()

def get_social():
    db.execute("SELECT platform, url FROM social")
    return {row[0]: row[1] for row in db.fetchall()}

def init_defaults():
    db.execute("DELETE FROM tariffs")
    tariffs = [
        ("СТАНДАРТНЫЙ ТАРИФ", 570000, 
         "12 фитнес-занятий\nБАДы, привезённые из Японии\nКонтроль веса", 
         "12 фитнес-занятий|БАДы, привезённые из Японии|Контроль веса"),
        ("ПРЕМИУМ ТАРИФ", 770000, 
         "27 фитнес-занятий\nБАДы, привезённые из Японии\nКонтроль веса", 
         "27 фитнес-занятий|БАДы, привезённые из Японии|Контроль веса"),
        ("VIP ГОДОВАЯ ПОДПИСКА", 7000000, 
         "3 фитнес-занятия в неделю\n10-дневный курс детокс-капельниц\n10-дневный курс общего массажа\nКонтроль веса", 
         "3 фитнес-занятия в неделю|10-дневный курс детокс-капельниц|10-дневный курс общего массажа|Контроль веса")
    ]
    for n, p, d, f in tariffs:
        db.execute("INSERT INTO tariffs (name, price, description, features) VALUES (?,?,?,?)", (n,p,d,f))
    
    db.execute("DELETE FROM social")
    social = [
        ("telegram", "https://t.me/shifaa_fitnes_club"),
        ("instagram", "https://www.instagram.com/shifaa_fit_club"),
        ("location", "https://maps.app.goo.gl/wpeXUcGWgoMzc5bs6")
    ]
    for pl, url in social:
        db.execute("INSERT INTO social (platform, url) VALUES (?,?)", (pl, url))
    conn.commit()

init_defaults()

def user_menu(m, lang=None):
    uid = m.from_user.id
    if lang is None:
        lang = get_lang(uid)
    
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton(get_text_by_lang(lang, "register"), callback_data="reg"),
        InlineKeyboardButton(get_text_by_lang(lang, "tariffs"), callback_data="tarifs"),
        InlineKeyboardButton(get_text_by_lang(lang, "contact"), callback_data="aloqa"),
        InlineKeyboardButton(get_text_by_lang(lang, "my_info"), callback_data="info")
    )
    kb.add(InlineKeyboardButton(get_text_by_lang(lang, "change_lang"), callback_data="change_lang"))
    
    bot.send_message(m.chat.id,
        get_text_by_lang(lang, "welcome"),
        reply_markup=kb, parse_mode="Markdown")

def admin_menu(m, lang=None):
    uid = m.from_user.id
    if lang is None:
        lang = get_lang(uid)
    
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton("📊 Mijozlar", callback_data="a_users"),
        InlineKeyboardButton("📈 Statistika", callback_data="a_stats"),
        InlineKeyboardButton("📨 Xabar yuborish", callback_data="a_broadcast"),
        InlineKeyboardButton("💰 Tariflar", callback_data="a_tariffs"),
        InlineKeyboardButton("🔗 Ijtimoiy tarmoqlar", callback_data="a_social"),
        InlineKeyboardButton(get_text_by_lang(lang, "change_lang"), callback_data="change_lang")
    )
    bot.send_message(m.chat.id, get_text_by_lang(lang, "admin"), reply_markup=kb, parse_mode="Markdown")

def tariff_buttons(uid):
    lang = get_lang(uid)
    tariffs = get_tariffs()
    kb = InlineKeyboardMarkup(row_width=1)
    for t in tariffs:
        kb.add(InlineKeyboardButton(f"💎 {t[1]} - {fmt_price(t[2])} so'm", callback_data=f"t_{t[0]}"))
    kb.add(InlineKeyboardButton(get_text_by_lang(lang, "back"), callback_data="back"))
    return kb

@bot.message_handler(commands=['start'])
def start(m):
    uid = m.from_user.id
    user = get_user(uid)
    
    if user and user[8]:
        lang = user[8]
        if uid in ADMINS:
            kb = InlineKeyboardMarkup(row_width=1)
            kb.add(
                InlineKeyboardButton(get_text_by_lang(lang, "admin_btn"), callback_data="admin_mode"),
                InlineKeyboardButton(get_text_by_lang(lang, "user_btn"), callback_data="user_mode")
            )
            bot.send_message(m.chat.id, 
                get_text_by_lang(lang, "admin_welcome"), 
                reply_markup=kb, parse_mode="Markdown")
        else:
            user_menu(m, lang)
        return
    
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("🇺🇿 O'zbekcha", callback_data="lang_uz"),
        InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru")
    )
    bot.send_message(m.chat.id,
        "🌐 *Tilni tanlang / Выберите язык*",
        reply_markup=kb, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: True)
def cb(call):
    uid = call.from_user.id
    
    if call.data.startswith("lang_"):
        selected_lang = call.data.split("_")[1]
        
        if exists(uid):
            db.execute("UPDATE users SET language=? WHERE user_id=?", (selected_lang, uid))
        else:
            db.execute("INSERT INTO users (user_id, language) VALUES (?,?)", (uid, selected_lang))
        conn.commit()
        
        bot.answer_callback_query(call.id, get_text_by_lang(selected_lang, "lang_changed"))
        
        if uid in ADMINS:
            kb = InlineKeyboardMarkup(row_width=1)
            kb.add(
                InlineKeyboardButton(get_text_by_lang(selected_lang, "admin_btn"), callback_data="admin_mode"),
                InlineKeyboardButton(get_text_by_lang(selected_lang, "user_btn"), callback_data="user_mode")
            )
            bot.send_message(call.message.chat.id, 
                get_text_by_lang(selected_lang, "admin_welcome"), 
                reply_markup=kb, parse_mode="Markdown")
        else:
            user_menu(call.message, selected_lang)
        return
    
    if call.data == "change_lang":
        kb = InlineKeyboardMarkup(row_width=2)
        kb.add(
            InlineKeyboardButton("🇺🇿 O'zbekcha", callback_data="lang_uz"),
            InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru")
        )
        bot.send_message(call.message.chat.id,
            "🌐 *Tilni tanlang / Выберите язык*",
            reply_markup=kb, parse_mode="Markdown")
        bot.answer_callback_query(call.id)
        return
    
    lang = get_lang(uid)
    
    if call.data == "admin_mode":
        admin_menu(call.message, lang)
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "user_mode":
        user_menu(call.message, lang)
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "reg":
        if exists(uid):
            u = get_user(uid)
            kb = InlineKeyboardMarkup(row_width=1)
            kb.add(
                InlineKeyboardButton(get_text_by_lang(lang, "tariffs"), callback_data="tarifs"),
                InlineKeyboardButton(get_text_by_lang(lang, "re_register"), callback_data="re_reg"),
                InlineKeyboardButton(get_text_by_lang(lang, "back"), callback_data="back")
            )
            bot.send_message(call.message.chat.id,
                get_text_by_lang(lang, "already_registered").format(
                    u[2] or "-", u[3] or "-", u[4] or "-",
                    u[5] or "Tanlanmagan", fmt_price(u[6]) if u[6] else "0"
                ),
                reply_markup=kb, parse_mode="Markdown")
        else:
            msg = bot.send_message(call.message.chat.id, get_text_by_lang(lang, "ask_name"))
            bot.register_next_step_handler(msg, get_name)
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "re_reg":
        db.execute("DELETE FROM users WHERE user_id=?", (uid,))
        conn.commit()
        msg = bot.send_message(call.message.chat.id, get_text_by_lang(lang, "ask_name"))
        bot.register_next_step_handler(msg, get_name)
        bot.answer_callback_query(call.id)
        return
    
    # ===== TARIFLAR (TILGA QARAB) =====
    if call.data == "tarifs":
        tariff_list = get_tariff_list(lang)
        text = get_text_by_lang(lang, "tariffs_title")
        text += "═" * 30 + "\n\n"
        
        for t in tariff_list:
            text += f"💎 *{t['name']}*\n"
            text += f"💰 {fmt_price(t['price'])} so'm\n"
            text += f"📌 {t['desc']}\n"
            for f in t['features']:
                text += f"✅ {f}\n"
            text += "\n" + "─" * 20 + "\n\n"
        
        text += get_text_by_lang(lang, "footer")
        
        bot.send_message(call.message.chat.id, text, reply_markup=tariff_buttons(uid), parse_mode="Markdown")
        bot.answer_callback_query(call.id)
        return
    
    if call.data.startswith("t_"):
        tariff_id = int(call.data.split("_")[1])
        if not exists(uid):
            bot.send_message(call.message.chat.id, get_text_by_lang(lang, "register_first"))
            bot.answer_callback_query(call.id)
            return
        db.execute("SELECT * FROM tariffs WHERE id=?", (tariff_id,))
        tariff = db.fetchone()
        if not tariff:
            bot.send_message(call.message.chat.id, get_text_by_lang(lang, "tariff_not_found"))
            bot.answer_callback_query(call.id)
            return
        u = get_user(uid)
        db.execute("UPDATE users SET tariff=?, price=?, date=? WHERE user_id=?",
            (tariff[1], tariff[2], datetime.now().strftime('%Y-%m-%d %H:%M:%S'), uid))
        conn.commit()
        
        send_admins(f"""
✅ *Yangi mijoz tarif tanladi!*

👤 *Ism:* {u[2]}
🎂 *Yosh:* {u[3]}
📱 *Telefon:* {u[4]}
📌 *Tarif:* {tariff[1]}
💰 *Narx:* {fmt_price(tariff[2])} so'm
🕐 *Vaqt:* {datetime.now().strftime('%d.%m.%Y %H:%M')}
        """)
        
        kb = InlineKeyboardMarkup()
        kb.add(InlineKeyboardButton(get_text_by_lang(lang, "contact"), callback_data="aloqa"))
        kb.add(InlineKeyboardButton(get_text_by_lang(lang, "back"), callback_data="back"))
        
        bot.send_message(call.message.chat.id,
            get_text_by_lang(lang, "tariff_selected").format(tariff[1], fmt_price(tariff[2])),
            reply_markup=kb, parse_mode="Markdown")
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "aloqa":
        social = get_social()
        text = get_text_by_lang(lang, "contact_text").format(
            social.get('telegram', ''),
            social.get('instagram', ''),
            social.get('location', '')
        )
        bot.send_message(call.message.chat.id, text, parse_mode="Markdown")
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "info":
        u = get_user(uid)
        if u:
            bot.send_message(call.message.chat.id,
                get_text_by_lang(lang, "my_info_text").format(
                    u[2] or "-", u[3] or "-", u[4] or "-",
                    u[5] or "❌ Tanlanmagan", fmt_price(u[6]) if u[6] else "0",
                    u[7] or "-"
                ),
                parse_mode="Markdown")
        else:
            bot.send_message(call.message.chat.id, get_text_by_lang(lang, "not_registered"))
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "a_users":
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        db.execute("SELECT * FROM users ORDER BY id DESC")
        users = db.fetchall()
        if not users:
            bot.send_message(call.message.chat.id, get_text_by_lang(lang, "no_users"))
        else:
            text = get_text_by_lang(lang, "users_list")
            for i, u in enumerate(users[:20], 1):
                text += f"{i}. 👤 {u[2] or '-'} | {u[3] or '-'} yosh\n"
                text += f"   📱 {u[4] or '-'}\n"
                text += f"   📌 {u[5] or 'Tarifsiz'} | 💰 {fmt_price(u[6]) if u[6] else '0'} so'm\n\n"
            if len(users) > 20:
                text += get_text_by_lang(lang, "total_users").format(len(users))
            bot.send_message(call.message.chat.id, text, parse_mode="Markdown")
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "a_stats":
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        db.execute("SELECT COUNT(*) FROM users")
        total = db.fetchone()[0]
        db.execute("SELECT tariff, COUNT(*) FROM users WHERE tariff NOT NULL GROUP BY tariff")
        stats = db.fetchall()
        db.execute("SELECT SUM(price) FROM users WHERE price NOT NULL")
        revenue = db.fetchone()[0] or 0
        
        text = get_text_by_lang(lang, "stats").format(total, fmt_price(revenue))
        if stats:
            for s in stats:
                text += f"   • {s[0]}: {s[1]} ta\n"
        else:
            text += get_text_by_lang(lang, "no_tariff_stats")
        
        bot.send_message(call.message.chat.id, text, parse_mode="Markdown")
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "a_broadcast":
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        msg = bot.send_message(call.message.chat.id, get_text_by_lang(lang, "broadcast"))
        bot.register_next_step_handler(msg, broadcast)
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "a_tariffs":
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        tariffs = get_tariffs()
        kb = InlineKeyboardMarkup(row_width=1)
        for t in tariffs:
            kb.add(InlineKeyboardButton(f"✏️ {t[1]} - {fmt_price(t[2])} so'm", callback_data=f"edit_tariff_{t[0]}"))
        kb.add(InlineKeyboardButton(get_text_by_lang(lang, "add_tariff"), callback_data="add_tariff"))
        kb.add(InlineKeyboardButton(get_text_by_lang(lang, "back"), callback_data="back_admin"))
        bot.send_message(call.message.chat.id, get_text_by_lang(lang, "tariff_manage"), reply_markup=kb, parse_mode="Markdown")
        bot.answer_callback_query(call.id)
        return
    
    if call.data.startswith("edit_tariff_"):
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        tariff_id = int(call.data.split("_")[2])
        db.execute("SELECT * FROM tariffs WHERE id=?", (tariff_id,))
        tariff = db.fetchone()
        kb = InlineKeyboardMarkup(row_width=2)
        kb.add(
            InlineKeyboardButton("📝 Nom", callback_data=f"edit_name_{tariff_id}"),
            InlineKeyboardButton("💰 Narx", callback_data=f"edit_price_{tariff_id}"),
            InlineKeyboardButton("📌 Tavsif", callback_data=f"edit_desc_{tariff_id}"),
            InlineKeyboardButton("✅ Xususiyat", callback_data=f"edit_features_{tariff_id}"),
            InlineKeyboardButton("🗑 O'chirish", callback_data=f"del_tariff_{tariff_id}"),
            InlineKeyboardButton("⬅️ Orqaga", callback_data="a_tariffs")
        )
        text = f"✏️ *{tariff[1]}*\n"
        text += f"💰 {fmt_price(tariff[2])} so'm\n"
        text += f"📌 {tariff[3]}\n\n"
        text += f"✅ *Xususiyatlar:*\n"
        if tariff[4]:
            for f in tariff[4].split("|"):
                text += f"   • {f}\n"
        bot.send_message(call.message.chat.id, text, reply_markup=kb, parse_mode="Markdown")
        bot.answer_callback_query(call.id)
        return
    
    if call.data.startswith("edit_name_"):
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        tariff_id = int(call.data.split("_")[2])
        msg = bot.send_message(call.message.chat.id, "✏️ Yangi nom:")
        bot.register_next_step_handler(msg, update_name, tariff_id)
        bot.answer_callback_query(call.id)
        return
    
    if call.data.startswith("edit_price_"):
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        tariff_id = int(call.data.split("_")[2])
        msg = bot.send_message(call.message.chat.id, "💰 Yangi narx (raqam):")
        bot.register_next_step_handler(msg, update_price, tariff_id)
        bot.answer_callback_query(call.id)
        return
    
    if call.data.startswith("edit_desc_"):
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        tariff_id = int(call.data.split("_")[2])
        msg = bot.send_message(call.message.chat.id, "📌 Yangi tavsif:")
        bot.register_next_step_handler(msg, update_desc, tariff_id)
        bot.answer_callback_query(call.id)
        return
    
    if call.data.startswith("edit_features_"):
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        tariff_id = int(call.data.split("_")[2])
        msg = bot.send_message(call.message.chat.id, "✅ Xususiyatlar (| bilan):")
        bot.register_next_step_handler(msg, update_features, tariff_id)
        bot.answer_callback_query(call.id)
        return
    
    if call.data.startswith("del_tariff_"):
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        tariff_id = int(call.data.split("_")[2])
        db.execute("DELETE FROM tariffs WHERE id=?", (tariff_id,))
        conn.commit()
        bot.send_message(call.message.chat.id, get_text_by_lang(lang, "tariff_deleted"))
        admin_menu(call.message, lang)
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "add_tariff":
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        msg = bot.send_message(call.message.chat.id, 
            get_text_by_lang(lang, "add_tariff_format"))
        bot.register_next_step_handler(msg, add_tariff)
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "a_social":
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        social = get_social()
        kb = InlineKeyboardMarkup(row_width=1)
        kb.add(
            InlineKeyboardButton("✏️ Telegram", callback_data="edit_social_telegram"),
            InlineKeyboardButton("✏️ Instagram", callback_data="edit_social_instagram"),
            InlineKeyboardButton("✏️ Lokatsiya", callback_data="edit_social_location"),
            InlineKeyboardButton("⬅️ Orqaga", callback_data="back_admin")
        )
        text = get_text_by_lang(lang, "social_manage").format(
            social.get('telegram', '❌'),
            social.get('instagram', '❌'),
            social.get('location', '❌')
        )
        bot.send_message(call.message.chat.id, text, reply_markup=kb, parse_mode="Markdown")
        bot.answer_callback_query(call.id)
        return
    
    if call.data.startswith("edit_social_"):
        if uid not in ADMINS: 
            bot.answer_callback_query(call.id)
            return
        platform = call.data.split("_")[2]
        msg = bot.send_message(call.message.chat.id, get_text_by_lang(lang, "edit_social").format(platform))
        bot.register_next_step_handler(msg, update_social, platform)
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "back":
        if uid in ADMINS:
            start(call.message)
        else:
            user_menu(call.message, lang)
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "back_admin":
        admin_menu(call.message, lang)
        bot.answer_callback_query(call.id)
        return

def get_name(m):
    uid = m.from_user.id
    lang = get_lang(uid)
    
    name = m.text.strip()
    if len(name) < 2:
        msg = bot.send_message(m.chat.id, get_text_by_lang(lang, "name_short"))
        bot.register_next_step_handler(msg, get_name)
        return
    msg = bot.send_message(m.chat.id, get_text_by_lang(lang, "ask_age"))
    bot.register_next_step_handler(msg, get_age, name)

def get_age(m, name):
    uid = m.from_user.id
    lang = get_lang(uid)
    
    try:
        age = int(m.text.strip())
        if age < 10 or age > 100:
            msg = bot.send_message(m.chat.id, get_text_by_lang(lang, "age_invalid"))
            bot.register_next_step_handler(msg, get_age, name)
            return
        msg = bot.send_message(m.chat.id, get_text_by_lang(lang, "ask_phone"))
        bot.register_next_step_handler(msg, get_phone, name, age)
    except:
        msg = bot.send_message(m.chat.id, get_text_by_lang(lang, "age_number"))
        bot.register_next_step_handler(msg, get_age, name)

def get_phone(m, name, age):
    uid = m.from_user.id
    lang = get_lang(uid)
    
    phone = m.text.strip()
    if not phone.startswith('+998') or len(phone) != 13:
        msg = bot.send_message(m.chat.id, get_text_by_lang(lang, "phone_invalid"))
        bot.register_next_step_handler(msg, get_phone, name, age)
        return
    
    try:
        db.execute("INSERT OR REPLACE INTO users (user_id, name, age, phone, date, language) VALUES (?,?,?,?,?,?)",
            (uid, name, age, phone, datetime.now().strftime('%Y-%m-%d %H:%M:%S'), lang))
        conn.commit()
    except Exception as e:
        bot.send_message(m.chat.id, f"❌ Xatolik: {e}")
        return
    
    send_admins(f"""
🆕 *Yangi mijoz ro'yxatdan o'tdi!*

👤 *Ism:* {name}
🎂 *Yosh:* {age}
📱 *Telefon:* {phone}
🌐 *Til:* {lang}
🕐 *Vaqt:* {datetime.now().strftime('%d.%m.%Y %H:%M')}
    """)
    
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton(get_text_by_lang(lang, "tariffs"), callback_data="tarifs"),
        InlineKeyboardButton(get_text_by_lang(lang, "contact"), callback_data="aloqa")
    )
    bot.send_message(m.chat.id,
        get_text_by_lang(lang, "registered").format(name, age, phone),
        reply_markup=kb, parse_mode="Markdown")

def update_name(m, tid):
    if m.from_user.id not in ADMINS: return
    db.execute("UPDATE tariffs SET name=? WHERE id=?", (m.text.strip(), tid))
    conn.commit()
    bot.send_message(m.chat.id, "✅ Yangilandi!")
    lang = get_lang(m.from_user.id)
    admin_menu(m, lang)

def update_price(m, tid):
    if m.from_user.id not in ADMINS: return
    try:
        db.execute("UPDATE tariffs SET price=? WHERE id=?", (int(m.text.strip()), tid))
        conn.commit()
        bot.send_message(m.chat.id, "✅ Yangilandi!")
        lang = get_lang(m.from_user.id)
        admin_menu(m, lang)
    except:
        bot.send_message(m.chat.id, "❌ Raqam kiriting!")

def update_desc(m, tid):
    if m.from_user.id not in ADMINS: return
    db.execute("UPDATE tariffs SET description=? WHERE id=?", (m.text.strip(), tid))
    conn.commit()
    bot.send_message(m.chat.id, "✅ Yangilandi!")
    lang = get_lang(m.from_user.id)
    admin_menu(m, lang)

def update_features(m, tid):
    if m.from_user.id not in ADMINS: return
    db.execute("UPDATE tariffs SET features=? WHERE id=?", (m.text.strip(), tid))
    conn.commit()
    bot.send_message(m.chat.id, "✅ Yangilandi!")
    lang = get_lang(m.from_user.id)
    admin_menu(m, lang)

def add_tariff(m):
    if m.from_user.id not in ADMINS: 
        return
    data = m.text.split("|")
    if len(data) < 3:
        bot.send_message(m.chat.id, "❌ Noto'g'ri format! Qayta urinib ko'ring.")
        return
    try:
        name = data[0].strip()
        price = int(data[1].strip())
        desc = data[2].strip()
        features = "|".join([d.strip() for d in data[3:]]) if len(data) > 3 else ""
        db.execute("INSERT INTO tariffs (name, price, description, features) VALUES (?,?,?,?)", (name, price, desc, features))
        conn.commit()
        bot.send_message(m.chat.id, "✅ {} qo'shildi!".format(name))
        lang = get_lang(m.from_user.id)
        admin_menu(m, lang)
    except:
        bot.send_message(m.chat.id, "❌ Xatolik! Qayta urinib ko'ring.")

def update_social(m, platform):
    if m.from_user.id not in ADMINS: return
    db.execute("UPDATE social SET url=? WHERE platform=?", (m.text.strip(), platform))
    conn.commit()
    bot.send_message(m.chat.id, f"✅ {platform} yangilandi!")
    lang = get_lang(m.from_user.id)
    admin_menu(m, lang)

def broadcast(m):
    if m.from_user.id not in ADMINS: return
    db.execute("SELECT user_id FROM users")
    users = db.fetchall()
    sent = 0
    failed = 0
    status = bot.send_message(m.chat.id, f"📨 Yuborilmoqda... Jami: {len(users)} ta")
    for u in users:
        try:
            bot.send_message(u[0], f"📢 *Xabar*\n\n{m.text}", parse_mode="Markdown")
            sent += 1
            time.sleep(0.05)
        except:
            failed += 1
    bot.edit_message_text(
        f"✅ *Tayyor!*\n\n✅ Yuborildi: {sent}\n❌ Yuborilmadi: {failed}", 
        m.chat.id, status.message_id, parse_mode="Markdown"
    )

@bot.message_handler(func=lambda m: True)
def other(m):
    uid = m.from_user.id
    lang = get_lang(uid)
    bot.send_message(m.chat.id, get_text_by_lang(lang, "unknown"))

if __name__ == "__main__":
    print("=" * 40)
    print("🤖 Shifaafit Ladies Club Bot")
    print("🌸 Ayollar uchun maxsus takliflar")
    print(f"👑 Adminlar: {ADMINS}")
    print("🚀 Ishga tushdi!")
    print("=" * 40)

    while True:
        try:
            bot.infinity_polling(
                timeout=60,
                long_polling_timeout=60
            )

        except Exception as e:
            print("❌ Bot xatosi:", e)
            print("🔄 5 sekunddan keyin qayta ishga tushadi...")
            time.sleep(5)
