import os
import json
import random
import asyncio
import logging
from datetime import datetime
from zoneinfo import ZoneInfo

import aiohttp
from aiohttp import web
from aiogram import Bot, Dispatcher, Router, F, BaseMiddleware
from aiogram.types import Message, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, BotCommand
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.utils.chat_action import ChatActionSender

BOT_TOKEN = os.getenv("BOT_TOKEN", "8735817305:AAEzAlm9A4HHYu7AojGXV-FI2pB1GcXJS8k")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
router = Router()

class InstantCallbackMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        if isinstance(event, CallbackQuery):
            try:
                await event.answer()
            except Exception:
                pass
        return await handler(event, data)

router.callback_query.middleware(InstantCallbackMiddleware())

OWNER_ID = 8791830931
SUPER_ADMIN_IDS = [8791830931]
ADMIN_L4_IDS = [8791830931]
MODERATOR_IDS = []
STAROSTA_IDS = []
HW_ASSISTANT_IDS = []
TESTER_IDS = []
TEACHER_CHAT_ID = 0
TEACHER_USERNAME = "@victoria197198"

ADMIN_L4_USERNAMES = ["@macar_dev_temp"]
MODERATOR_USERNAMES = []
STAROSTA_USERNAMES = []
ASSISTANT_USERNAMES = []

USER_USERNAMES = {
    "@macar_dev_temp": 8791830931,
}

USER_USERNAMES_TEXT = {
    "@ilona_x": "Ілона",
    "@selarkin": "Роман",
    "@play.funtime.su": "Едуард",
    "@marri_chk": "Марічка",
    "@myveronichkam": "Вероніка",
    "@Red_tea21": "Назарій",
    "@Mi42a": "Мирослава",
    "@sanichka_gg": "Олександр",
    "@shadow123446": "Емілія",
    "@ezhik_lite": "Артем",
    "@Vladore1488": "Колодинський Богдан",
    "@Sharik_xd": "Ковальчук Богдан",
    "@victoria197198": "Бакланова Вікторія Олександрівна",
    "@Mishaelal": "Михайло",
}

USER_TELEGRAM_NAMES = {
    8791830931: "Макар"
}

BIRTHDAYS_DB = {
    "18.11": ["Михайло"],
    "17.06": ["Назарій"],
    "31.05": ["Марія"],
    "04.06": ["Максим", "Емілія"],
    "16.05": ["Дмитро"],
    "20.01": ["Данило"],
    "16.09": ["Ангеліна"],
    "27.10": ["Маргарита"],
    "19.04": ["Єва"],
    "15.02": ["Владислав"],
    "24.10": ["Ковальчук Богдан"],
    "26.01": ["Ілля"],
    "23.09": ["Колодинський Богдан"],
    "07.09": ["Ілона"],
    "12.09": ["Олександр"],
    "06.12": ["Макар"],
    "18.10": ["Матвій"],
    "04.01": ["Артем"],
    "09.10": ["Софія"],
    "27.06": ["Вероніка"],
    "03.02": ["Мирослава"],
    "03.04": ["Роман"],
    "02.01": ["Андрій"],
    "27.12": ["Едуард"]
}

RANDOM_NAMES = [
    "Макар", "Ілона", "Роман", "Едуард", "Марія", "Вероніка", "Назарій",
    "Мирослава", "Олександр", "Емілія", "Артем", "Колодинський Богдан",
    "Ковальчук Богдан", "Михайло", "Максим", "Дмитро", "Данило",
    "Ангеліна", "Маргарита", "Єва", "Владислав", "Ілля", "Матвій", "Софія", "Андрій"
]

USER_BALANCES = {8791830931: 10000}
USER_LAST_CASE = {}
USER_LAST_PREDICTION = {}
USER_TODAY_PREDICTION = {}
USER_ITEMS = {}
USER_CUSTOM_TAGS = {}
USER_ACHIEVEMENTS = {
    "Макар": ["👑 Творець системи 7-В", "💻 Головний розробник"],
}
PENDING_ACHIEVS = {}
ACTIVE_DUELS = {}

CHAT_REGISTERED_USERS = {}
MUTED_USERS = {}
BANNED_USERS = []
ABSENT_TODAY_LIST = []

IS_TESTING_MODE = False
CURRENT_SECRET_AGENT_ID = 0
AGENT_HAS_SENT_SECRET = False

IMPORTANT_ANNOUNCEMENT = "📌 Актуальних оголошень поки що немає."
BOOKS_DATA = "📚 Електронні підручники 7 класу НУШ доступні у меню вище."

SUBJECT_NAMES = {
    "algebra": "📐 Алгебра",
    "geometry": "📐 Геометрія",
    "physics": "🧲 Фізика",
    "chemistry": "🧪 Хімія",
    "biology": "🧬 Біологія",
    "geography": "🌍 Географія",
    "hist_ua": "📜 Історія України",
    "hist_world": "🏰 Всесвітня історія",
    "lang_ua": "🇺🇦 Українська мова",
    "lit_ua": "📚 Українська література",
    "lit_world": "🗺️ Зарубіжна література",
    "english": "🇬🇧 Англійська мова",
    "inf": "💻 Інформатика",
    "tech": "🛠️ Технології",
    "art": "🎨 Мистецтво",
    "health": "🩺 ЗБД"
}

HOMEWORK_DATA = {k: "Завдання поки що не додано." for k in SUBJECT_NAMES}

DAY_NAMES = {
    "mon": "Понеділок",
    "tue": "Вівторок",
    "wed": "Середа",
    "thu": "Четвер",
    "fri": "П'ятниця"
}

SCHEDULE_DATA = {
    "mon": (
        "📅 **Понеділок:**\n\n"
        "1. ЗБД / Зар. літ.\n"
        "2. Фізика\n"
        "3. Фізкультура\n"
        "4. Укр. література\n"
        "5. Алгебра\n"
        "6. Англійська\n"
        "7. Географія"
    ),
    "tue": (
        "📅 **Вівторок:**\n\n"
        "1. Історія\n"
        "2. Біологія\n"
        "3. Геометрія\n"
        "4. Укр. мова\n"
        "5. ЗБД\n"
        "6. Інформатика\n"
        "7. Технології"
    ),
    "wed": (
        "📅 **Середа:**\n\n"
        "1. Укр. мова\n"
        "2. Хімія\n"
        "3. Зар. література\n"
        "4. Фізкультура\n"
        "5. Алгебра\n"
        "6. Англійська\n"
        "7. Географія"
    ),
    "thu": (
        "📅 **Четвер:**\n\n"
        "1. Англ. / Біологія\n"
        "2. Фізика\n"
        "3. Мистецтво\n"
        "4. Укр. мова\n"
        "5. Геометрія\n"
        "6. Інформатика\n"
        "7. Історія"
    ),
    "fri": (
        "📅 **П'ятниця:**\n\n"
        "1. Історія\n"
        "2. Мистецтво\n"
        "3. Англійська\n"
        "4. Укр. література\n"
        "5. Фізкультура\n"
        "6. Біологія\n"
        "7. Алгебра"
    )
}


PREDICTIONS = [
    "Сьогодні тебе не викличуть до дошки, якщо не будеш крутитися! 🍀",
    "Очікуй на приємну оцінку з предмета, до якого навіть не готувався! 🌟",
    "Сьогодні твій день — сміливо бери участь у дуелях на Сімки! ⚔️",
    "Будь уважним на перерві — можливий несподіваний сюрприз! 🎁",
    "Сьогодні вчителі будуть у чудовому настрої! 😎",
    "Хтось із однокласників сьогодні попросить у тебе списати! 📝",
    "Твоя інтуїція на контрольній спрацює на 100%! 🧠"
]

class BotStates(StatesGroup):
    waiting_for_question = State()
    waiting_for_hw_text = State()
    waiting_for_schedule_text = State()
    waiting_for_important_text = State()
    waiting_for_books_text = State()
    waiting_for_absence_info = State()
    waiting_for_custom_tag = State()
    admin_input_achievement = State()
    user_in_chat_window = State()

DB_FILE = "database.json"

def save_db():
    try:
        data = {
            "USER_USERNAMES": USER_USERNAMES,
            "USER_TELEGRAM_NAMES": {str(k): v for k, v in USER_TELEGRAM_NAMES.items()},
            "USER_BALANCES": {str(k): v for k, v in USER_BALANCES.items()},
            "USER_CUSTOM_TAGS": {str(k): v for k, v in USER_CUSTOM_TAGS.items()},
            "USER_ACHIEVEMENTS": USER_ACHIEVEMENTS,
            "ADMIN_L4_IDS": ADMIN_L4_IDS,
            "MODERATOR_IDS": MODERATOR_IDS,
            "STAROSTA_IDS": STAROSTA_IDS,
            "HW_ASSISTANT_IDS": HW_ASSISTANT_IDS,
            "ADMIN_L4_USERNAMES": ADMIN_L4_USERNAMES,
            "MODERATOR_USERNAMES": MODERATOR_USERNAMES,
            "STAROSTA_USERNAMES": STAROSTA_USERNAMES,
            "ASSISTANT_USERNAMES": ASSISTANT_USERNAMES,
            "HOMEWORK_DATA": HOMEWORK_DATA,
            "SCHEDULE_DATA": SCHEDULE_DATA,
            "IMPORTANT_ANNOUNCEMENT": IMPORTANT_ANNOUNCEMENT,
            "BOOKS_DATA": BOOKS_DATA,
            "TEACHER_CHAT_ID": TEACHER_CHAT_ID
        }
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    except Exception as e:
        logging.error("DB Save Error: " + str(e))

def load_db():
    global USER_USERNAMES, USER_TELEGRAM_NAMES, USER_BALANCES, USER_CUSTOM_TAGS, USER_ACHIEVEMENTS
    global ADMIN_L4_IDS, MODERATOR_IDS, STAROSTA_IDS, HW_ASSISTANT_IDS
    global ADMIN_L4_USERNAMES, MODERATOR_USERNAMES, STAROSTA_USERNAMES, ASSISTANT_USERNAMES
    global HOMEWORK_DATA, SCHEDULE_DATA, IMPORTANT_ANNOUNCEMENT, BOOKS_DATA, TEACHER_CHAT_ID
    try:
        if os.path.exists(DB_FILE):
            with open(DB_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            USER_USERNAMES.update(data.get("USER_USERNAMES", {}))
            for k, v in data.get("USER_TELEGRAM_NAMES", {}).items():
                USER_TELEGRAM_NAMES[int(k)] = v
            for k, v in data.get("USER_BALANCES", {}).items():
                USER_BALANCES[int(k)] = v
            for k, v in data.get("USER_CUSTOM_TAGS", {}).items():
                USER_CUSTOM_TAGS[int(k)] = v
            USER_ACHIEVEMENTS.update(data.get("USER_ACHIEVEMENTS", {}))
            if data.get("ADMIN_L4_IDS"): ADMIN_L4_IDS[:] = data["ADMIN_L4_IDS"]
            if data.get("MODERATOR_IDS"): MODERATOR_IDS[:] = data["MODERATOR_IDS"]
            if data.get("STAROSTA_IDS"): STAROSTA_IDS[:] = data["STAROSTA_IDS"]
            if data.get("HW_ASSISTANT_IDS"): HW_ASSISTANT_IDS[:] = data["HW_ASSISTANT_IDS"]
            if data.get("ADMIN_L4_USERNAMES"): ADMIN_L4_USERNAMES[:] = data["ADMIN_L4_USERNAMES"]
            if data.get("MODERATOR_USERNAMES"): MODERATOR_USERNAMES[:] = data["MODERATOR_USERNAMES"]
            if data.get("STAROSTA_USERNAMES"): STAROSTA_USERNAMES[:] = data["STAROSTA_USERNAMES"]
            if data.get("ASSISTANT_USERNAMES"): ASSISTANT_USERNAMES[:] = data["ASSISTANT_USERNAMES"]
            HOMEWORK_DATA.update(data.get("HOMEWORK_DATA", {}))
            SCHEDULE_DATA.update(data.get("SCHEDULE_DATA", {}))
            IMPORTANT_ANNOUNCEMENT = data.get("IMPORTANT_ANNOUNCEMENT", IMPORTANT_ANNOUNCEMENT)
            BOOKS_DATA = data.get("BOOKS_DATA", BOOKS_DATA)
            TEACHER_CHAT_ID = data.get("TEACHER_CHAT_ID", TEACHER_CHAT_ID)
    except Exception as e:
        logging.error("DB Load Error: " + str(e))

def has_access(user_id: int) -> bool:
    if not IS_TESTING_MODE:
        return True
    allowed = set(SUPER_ADMIN_IDS + ADMIN_L4_IDS + MODERATOR_IDS + STAROSTA_IDS + HW_ASSISTANT_IDS + TESTER_IDS)
    return user_id in allowed

async def send_human_message(message: Message, text: str, reply_markup=None):
    await message.answer(text, reply_markup=reply_markup, parse_mode="Markdown")

def get_main_menu(user_id: int) -> ReplyKeyboardMarkup:
    kb = [
        [KeyboardButton(text="🗓️ Розклад"), KeyboardButton(text="📝 ДЗ")],
        [KeyboardButton(text="📚 Книги"), KeyboardButton(text="📌 Важливе")],
        [KeyboardButton(text="🤖 ШІ Допомога"), KeyboardButton(text="🎲 Рандом")],
        [KeyboardButton(text="🔊 Чат класу"), KeyboardButton(text="⚙️ Налаштування")]
    ]
    all_admins = set(SUPER_ADMIN_IDS + ADMIN_L4_IDS + MODERATOR_IDS + STAROSTA_IDS + HW_ASSISTANT_IDS)
    if user_id in all_admins or user_id == TEACHER_CHAT_ID:
        kb.append([KeyboardButton(text="🛠️ Admin Panel")])
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

def get_ai_mode_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="🛑 Вийти з режиму ШІ")]], resize_keyboard=True)

def get_chat_exit_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="🚪 Вийти з чату")]], resize_keyboard=True)

def get_subjects_menu(prefix: str) -> InlineKeyboardMarkup:
    buttons = []
    row = []
    for code, name in SUBJECT_NAMES.items():
        row.append(InlineKeyboardButton(text=name, callback_data=prefix + "_" + code))
        if len(row) == 2:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_days_menu(prefix: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Понеділок", callback_data=prefix + "_mon"), InlineKeyboardButton(text="Вівторок", callback_data=prefix + "_tue")],
        [InlineKeyboardButton(text="Середа", callback_data=prefix + "_wed"), InlineKeyboardButton(text="Четвер", callback_data=prefix + "_thu")],
        [InlineKeyboardButton(text="П'ятниця", callback_data=prefix + "_fri")]
    ])

settings_interactive_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🏆 Досягнення", callback_data="profile_achievements"), InlineKeyboardButton(text="🔮 Передбачення", callback_data="profile_prediction")],
    [InlineKeyboardButton(text="🎁 Щоденний Подарунок", callback_data="economy_get_gift"), InlineKeyboardButton(text="🛒 Магазин Сімок", callback_data="economy_open_shop")],
    [InlineKeyboardButton(text="👑 Топ Шейхів класу", callback_data="economy_top_sheikhs")],
    [InlineKeyboardButton(text="🔔 Дзвінки", callback_data="profile_bells"), InlineKeyboardButton(text="📜 Лог оновлень", callback_data="profile_changelog")],
    [InlineKeyboardButton(text="ℹ️ Про проєкт (Для журі)", callback_data="profile_about")]
])

def get_admin_menu_keyboard(user_id: int) -> InlineKeyboardMarkup:
    kb = []
    if user_id in SUPER_ADMIN_IDS or user_id in ADMIN_L4_IDS or user_id in STAROSTA_IDS or user_id in HW_ASSISTANT_IDS:
        kb.append([InlineKeyboardButton(text="📝 Змінити ДЗ", callback_data="admin_add_hw")])
    if user_id in SUPER_ADMIN_IDS or user_id in ADMIN_L4_IDS or user_id in STAROSTA_IDS:
        kb.append([InlineKeyboardButton(text="🗓️ Змінити Розклад", callback_data="admin_edit_sch")])
        kb.append([InlineKeyboardButton(text="📌 Змінити Важливе", callback_data="admin_add_important"), InlineKeyboardButton(text="📚 Змінити Книги", callback_data="admin_edit_books")])
        kb.append([InlineKeyboardButton(text="📋 Відмітити відсутніх", callback_data="admin_mark_attendance"), InlineKeyboardButton(text="📤 Звіт вчителю", callback_data="admin_send_report")])
    if user_id == OWNER_ID:
        status = "🟢 ОН" if IS_TESTING_MODE else "🔴 ОФФ"
        kb.append([InlineKeyboardButton(text="🛠️ Тест-Режим: " + status, callback_data="admin_toggle_test")])
    return InlineKeyboardMarkup(inline_keyboard=kb)

@router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    user_id = message.from_user.id
    username = message.from_user.username
    first_name = message.from_user.first_name or "Учень"
    
    if username:
        user_key = "@" + username.lower()
        USER_USERNAMES[user_key] = user_id
        USER_TELEGRAM_NAMES[user_id] = USER_USERNAMES_TEXT.get(user_key, first_name)
        if user_key == TEACHER_USERNAME.lower():
            global TEACHER_CHAT_ID
            TEACHER_CHAT_ID = user_id
        if user_key in ADMIN_L4_USERNAMES and user_id not in ADMIN_L4_IDS:
            ADMIN_L4_IDS.append(user_id)
        if user_key in MODERATOR_USERNAMES and user_id not in MODERATOR_IDS:
            MODERATOR_IDS.append(user_id)
        if user_key in STAROSTA_USERNAMES and user_id not in STAROSTA_IDS:
            STAROSTA_IDS.append(user_id)
        if user_key in ASSISTANT_USERNAMES and user_id not in HW_ASSISTANT_IDS:
            HW_ASSISTANT_IDS.append(user_id)
    else:
        USER_TELEGRAM_NAMES[user_id] = first_name

    if user_id not in USER_BALANCES:
        USER_BALANCES[user_id] = 50
    save_db()

    if not has_access(user_id):
        await message.answer("🛠️ Бот зараз у закритому режимі тестування.")
        return

    display_name = USER_TELEGRAM_NAMES.get(user_id, first_name)
    await send_human_message(
        message,
        "👋 **Привіт, " + str(display_name) + "!**\n\nШкільний бот **«Хелпер»** готовий до роботи. Обери потрібний розділ у меню нижче (або введи `/help` для перегляду команд):",
        reply_markup=get_main_menu(user_id)
    )

@router.message(F.text == "📝 ДЗ")
async def show_hw_subjects(message: Message):
    if not has_access(message.from_user.id): return
    await send_human_message(message, "📚 Обери предмет, щоб переглянути домашнє завдання:", reply_markup=get_subjects_menu("vhw"))

@router.callback_query(F.data.startswith("vhw_"))
async def process_view_hw(callback: CallbackQuery):
    subj = callback.data.replace("vhw_", "")
    hw_text = HOMEWORK_DATA.get(subj, "Завдання не знайдено.")
    await callback.message.edit_text(
        text="📝 **Домашнє завдання (" + str(SUBJECT_NAMES.get(subj, 'Предмет')) + "):**\n\n" + str(hw_text),
        reply_markup=get_subjects_menu("vhw"),
        parse_mode="Markdown"
    )

@router.message(F.text == "🗓️ Розклад")
async def show_schedule_days(message: Message):
    if not has_access(message.from_user.id): return
    await send_human_message(message, "🗓️ Обери день тижня:", reply_markup=get_days_menu("sch"))

@router.callback_query(F.data.startswith("sch_"))
async def process_schedule_callback(callback: CallbackQuery):
    day = callback.data.replace("sch_", "")
    await callback.message.edit_text(
        text=SCHEDULE_DATA.get(day, "⚠️ Нічого немає."),
        reply_markup=get_days_menu("sch"),
        parse_mode="Markdown"
    )

BOOKS_CATALOG = {
    "algebra": (
        "📐 **Алгебра 7 клас (О. С. Істер, 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "geometry": (
        "📐 **Геометрія 7 клас (О. С. Істер, 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "physics": (
        "🧲 **Фізика 7 клас (С. О. Довгий та ін., 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "chemistry": (
        "🧪 **Хімія 7 клас (О. Г. Ярошенко, 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "biology": (
        "🧬 **Біологія 7 клас (О. В. Тагліна та ін., 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "geography": (
        "🌍 **Географія 7 клас (В. М. Бойко та ін., 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "hist_ua": (
        "📜 **Історія України 7 клас (О. Є. Панарін, 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "hist_world": (
        "🏰 **Всесвітня історія 7 клас (О. І. Пометун та ін., 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "lang_ua": (
        "🇺🇦 **Українська мова 7 клас (А. В. Онатій, Т. П. Ткачук, 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "english": (
        "🇬🇧 **Англійська мова 7 клас (H. Q. Mitchell — Full Blast Plus 7, 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua + Аудіо](https://google.com)"
    ),
    "inf": (
        "💻 **Інформатика 7 клас (Н. В. Морзе, О. В. Барна, 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "tech": (
        "🛠️ **Технології 7 клас (І. Ю. Ходзицька та ін., 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n"
        "• 📥 [Сторінка на Shkola.in.ua](https://google.com)"
    ),
    "lit_ua": (
        "📚 **Українська література 7 клас (О. В. Калинич, 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n\n"
        "🎭 **Художні твори та вірші (Текст + Аудіокниги):**\n"
        "1. **Народні пісні:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "2. **І. Франко — «Захар Беркут»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "3. **Т. Шевченко — «Тополя», «Заповіт»:** [📖 Тополя](https://google.com) | [📖 Заповіт](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "4. **А. Чайковський — «За сестрою»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "5. **М. Стельмах — «Гуси-лебеді летять»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "6. **Г. Тютюнник — «Климко»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "7. **Л. Костенко — «Крила», «Кольорові миші»:** [📖 Крила](https://google.com) | [📖 Миші](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "8. **В. Симоненко — «Лебеді материнства»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "9. **Л. Пономаренко — «Гер переможений»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)"
    ),
    "lit_world": (
        "🗺️ **Зарубіжна література 7 клас (О. М. Ніколенко та ін., 2024 НУШ):**\n"
        "• 📖 [Відкрити підручник онлайн](https://google.com)\n\n"
        "🎭 **Художні твори та балади (Текст + Аудіокниги):**\n"
        "1. **Ф. Шиллер — «Рукавичка»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "2. **А. Міцкевич — «Світязь»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "3. **Р. Л. Стівенсон — «Вересовий трунок»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "4. **В. Скотт — «Айвенго»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "5. **А. Конан Дойл — «Пістрява стрічка»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "6. **Е. А. По — «Золотий жук»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "7. **О. Генрі — «Останній листок», «Дари волхвів»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "8. **Р. Акутаґава — «Павутинка»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)\n"
        "9. **Д. В. Джонс — «Мандрівний замок Хаула»:** [📖 Текст](https://google.com) | [🎧 Аудіо](https://youtube.com)"
    )
}

@router.message(F.text == "📚 Книги")
async def handle_show_books(message: Message):
    if not has_access(message.from_user.id): return
    await send_human_message(
        message,
        "📚 **Бібліотека 7-В класу (НУШ):**\n\nОбери предмет, щоб відкрити свій підручник онлайн (а для літератури — усі художні твори та аудіокниги):",
        reply_markup=get_subjects_menu("book")
    )

@router.callback_query(F.data.startswith("book_"))
async def process_book_subject(callback: CallbackQuery):
    subj = callback.data.replace("book_", "")
    content = BOOKS_CATALOG.get(subj, "📚 Підручник для цього предмету ще додається.\n\n" + str(BOOKS_DATA))
    await callback.message.edit_text(
        text=content,
        reply_markup=get_subjects_menu("book"),
        parse_mode="Markdown",
        disable_web_page_preview=True
    )

@router.message(F.text == "📌 Важливе")
async def handle_important(message: Message):
    if not has_access(message.from_user.id): return
    await send_human_message(message, IMPORTANT_ANNOUNCEMENT)

@router.message(F.text == "🤖 ШІ Допомога")
async def handle_ai_start(message: Message, state: FSMContext):
    if not has_access(message.from_user.id): return
    await message.answer("🤖 **Режим ШІ-Помічника увімкнено!** Напиши своє запитання:", reply_markup=get_ai_mode_menu(), parse_mode="Markdown")
    await state.set_state(BotStates.waiting_for_question)

@router.message(F.text == "🛑 Вийти з режиму ШІ")
async def handle_ai_exit(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("🏠 Ви повернулися в головне меню.", reply_markup=get_main_menu(message.from_user.id))

@router.message(BotStates.waiting_for_question)
async def process_ai_question(message: Message, state: FSMContext):
    if message.text and message.text.startswith("/"):
        await state.clear()
        return
    async with ChatActionSender.typing(bot=bot, chat_id=message.chat.id):
        system_prompt = "Ти шкільний ШІ-помічник для учнів 7-В класу. Відповідай чітко, зрозуміло та українською мовою."
        encoded = aiohttp.helpers.urlencode({"prompt": message.text, "system": system_prompt, "model": "mistral-large"})
        url = "https://pollinations.ai?" + str(encoded)
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=20) as resp:
                    ai_response = await resp.text() if resp.status == 200 else "⚠️ Сервер ШІ перевантажений, спробуй ще раз."
        except Exception:
            ai_response = "❌ Помилка з'єднання з ШІ. Спробуй пізніше."
    await message.answer("🤖 **Відповідь ШІ:**\n\n" + str(ai_response.strip()), reply_markup=get_ai_mode_menu())

@router.message(F.text == "🎲 Рандом")
async def handle_random_picker(message: Message):
    if not has_access(message.from_user.id): return
    chosen = random.choice(RANDOM_NAMES)
    await send_human_message(message, "🎲 **Випадковий вибір:**\n\n👉 **" + str(chosen) + "**!")

@router.message(F.text == "⚙️ Налаштування")
async def handle_settings(message: Message):
    if not has_access(message.from_user.id): return
    bal = USER_BALANCES.get(message.from_user.id, 0)
    await send_human_message(
        message,
        "⚙️ **Налаштування та профіль**\n\n💰 Твій баланс: **" + str(bal) + " Сімок** 🪙",
        reply_markup=settings_interactive_menu
    )

@router.callback_query(F.data == "profile_achievements")
async def process_achievements(callback: CallbackQuery):
    u_name = USER_TELEGRAM_NAMES.get(callback.from_user.id, "Учень")
    ach_list = USER_ACHIEVEMENTS.get(u_name, ["🥈 Активний учень 7-В класу"])
    await callback.message.edit_text(
        text="🏆 **Твої досягнення (" + str(u_name) + "):**\n\n" + "\n".join(ach_list),
        reply_markup=settings_interactive_menu,
        parse_mode="Markdown"
    )

@router.callback_query(F.data == "profile_prediction")
async def process_prediction(callback: CallbackQuery):
    user_id = callback.from_user.id
    today_str = datetime.now(ZoneInfo("Europe/Kiev")).strftime("%d.%m.%Y")
    if USER_LAST_PREDICTION.get(user_id) == today_str and user_id in USER_TODAY_PREDICTION:
        saved_pred = USER_TODAY_PREDICTION[user_id]
        await callback.message.answer(
            "🔮 **Ти вже витягнув своє передбачення на сьогодні!**\n\n"
            "Твоє пророцтво дня:\n«_" + str(saved_pred) + "_»\n\n"
            "⏳ _Нове передбачення стане доступним завтра після 00:00!_",
            parse_mode="Markdown"
        )
        return
    new_pred = random.choice(PREDICTIONS)
    USER_LAST_PREDICTION[user_id] = today_str
    USER_TODAY_PREDICTION[user_id] = new_pred
    await callback.message.answer("🔮 **Твоє передбачення на сьогодні:**\n\n" + str(new_pred), parse_mode="Markdown")

@router.callback_query(F.data == "profile_changelog")
async def process_changelog(callback: CallbackQuery):
    await callback.message.edit_text(
        text="📜 **Лог оновлень (v4.0 Final):**\n\n"
             "• 📚 Бібліотека підручників 7 класу НУШ + література (тексти й аудіо)\n"
             "• 🎂 Автоматичні привітання з Днем народження о 08:30 за Києвом\n"
             "• ⚔️ Гладіаторські дуелі `/duel` та перекази `/pay`\n"
             "• 💾 Повне збереження бази даних у JSON",
        reply_markup=settings_interactive_menu,
        parse_mode="Markdown"
    )

@router.callback_query(F.data == "profile_about")
async def process_about_project(callback: CallbackQuery):
    about_text = (
        "ℹ️ **Про проєкт: Шкільний Екосистемний Бот «Хелпер»**\n\n"
        "🎯 **Мета проєкту:**\n"
        "Автоматизація навчального процесу, облік відвідуваності, швидкий доступ до підручників та гейміфікація шкільного життя.\n\n"
        "⚙️ **Технічний стек та архітектура:**\n"
        "• **Мова та фреймворк:** Python 3.11+, асинхронна бібліотека `aiogram 3.x`\n"
        "• **Машина станів (FSM):** Багаторівневі сценарії введення даних (`StatesGroup`)\n"
        "• **Фонові процеси:** `asyncio` (таймер привітань на 08:30 за `ZoneInfo('Europe/Kiev')`, автопінг сервера)\n"
        "• **Веб-сервер та хостинг:** Вбудований `aiohttp` health-check сервер, деплой на Render\n"
        "• **Безпека та права (RBAC):** 5-рівнева рольова модель доступу з логуванням та премодерацією\n"
        "• **Сховище:** Локальна БД на базі `JSON` з автозбереженням станів\n\n"
        "👨‍💻 **Автор та розробник:** Макар (учень 7-В класу)"
    )
    await callback.message.edit_text(text=about_text, reply_markup=settings_interactive_menu, parse_mode="Markdown")

@router.callback_query(F.data == "profile_bells")
async def process_smart_school_bells(callback: CallbackQuery):
    now = datetime.now(ZoneInfo("Europe/Kiev"))
    if now.weekday() >= 5:
        await callback.message.edit_text("🛌 **Зараз немає уроків!** Сьогодні вихідний! 🎉", reply_markup=settings_interactive_menu, parse_mode="Markdown")
        return
    cur = now.hour * 60 + now.minute
    blocks = [
        {"lesson": 1, "start": 8*60+30, "end": 9*60+15},
        {"lesson": 2, "start": 9*60+35, "end": 10*60+20},
        {"lesson": 3, "start": 10*60+40, "end": 11*60+25},
        {"lesson": 4, "start": 11*60+45, "end": 12*60+30},
        {"lesson": 5, "start": 12*60+50, "end": 13*60+35},
        {"lesson": 6, "start": 13*60+45, "end": 14*60+30},
        {"lesson": 7, "start": 14*60+40, "end": 15*60+25}
    ]
    if cur < blocks[0]["start"]:
        await callback.message.edit_text("☕ **Навчання ще не почалося!** Уроки стартують о 08:30.", reply_markup=settings_interactive_menu, parse_mode="Markdown")
        return
    if cur > blocks[-1]["end"]:
        await callback.message.edit_text("🎒 **Зараз немає уроків!** Всі уроки на сьогодні закінчилися!", reply_markup=settings_interactive_menu, parse_mode="Markdown")
        return
    for b in blocks:
        if b["start"] <= cur <= b["end"]:
            await callback.message.edit_text("📚 **ЗАРАЗ ЙДЕ " + str(b["lesson"]) + "-й УРОК!**\n⏱️ Кінець уроку о **" + f"{b['end']//60:02d}:{b['end']%60:02d}" + "**.", reply_markup=settings_interactive_menu, parse_mode="Markdown")
            return
    await callback.message.edit_text("🍕 **ЗАРАЗ ПЕРЕМІНА!**", reply_markup=settings_interactive_menu, parse_mode="Markdown")

@router.callback_query(F.data == "economy_back_to_settings")
async def process_back_to_settings(callback: CallbackQuery):
    bal = USER_BALANCES.get(callback.from_user.id, 0)
    await callback.message.edit_text("⚙️ **Налаштування та профіль**\n\n💰 Твій баланс: **" + str(bal) + " Сімок** 🪙", reply_markup=settings_interactive_menu, parse_mode="Markdown")

@router.callback_query(F.data == "economy_get_gift")
async def process_daily_gift(callback: CallbackQuery):
    user_id = callback.from_user.id
    today_str = datetime.now(ZoneInfo("Europe/Kiev")).strftime("%d.%m.%Y")
    if USER_LAST_CASE.get(user_id) == today_str:
        await callback.message.answer("⏳ **Ти вже забирав щоденний подарунок сьогодні!** Приходь завтра.", parse_mode="Markdown")
        return
    reward = random.randint(30, 100)
    USER_LAST_CASE[user_id] = today_str
    USER_BALANCES.update({user_id: USER_BALANCES.get(user_id, 0) + reward})
    save_db()
    await callback.message.answer("🎁 **Щоденний бонус!** Тобі випало **+" + str(reward) + " Сімок** 🪙!", parse_mode="Markdown")

@router.callback_query(F.data == "economy_top_sheikhs")
async def process_top_sheikhs(callback: CallbackQuery):
    sorted_bal = sorted(USER_BALANCES.items(), key=lambda x: x[1], reverse=True)
    text = "👑 **ТОП-10 НАЙБАГАТШИХ УЧНІВ 7-В КЛАСУ** 🪙\n\n"
    medals = {1: "🥇", 2: "🥈", 3: "🥉"}
    rank = 1
    for uid, bal in sorted_bal:
        if uid == OWNER_ID:
            continue
        name = USER_TELEGRAM_NAMES.get(uid, "Учень (" + str(uid)[:4] + "...)")
        text += medals.get(rank, "📋") + " **" + str(rank) + " місце:** " + str(name) + " — **" + str(bal) + " Сімок** 🪙\n"
        rank += 1
        if rank > 10:
            break
    if rank == 1:
        text += "_Поки що немає даних._"
    await callback.message.edit_text(text=text, reply_markup=settings_interactive_menu, parse_mode="Markdown")

@router.callback_query(F.data == "economy_open_shop")
async def process_open_shop(callback: CallbackQuery):
    bal = USER_BALANCES.get(callback.from_user.id, 0)
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🃏 Шпаргалка (50 Сімок)", callback_data="buy_shpora")],
        [InlineKeyboardButton(text="🛡️ Anti-Мут (100 Сімок)", callback_data="buy_antimut")],
        [InlineKeyboardButton(text="🏷️ Власний Тег у чаті (150 Сімок)", callback_data="buy_customtag")],
        [InlineKeyboardButton(text="🕵️‍♂️ Найняти Детектива (200 Сімок)", callback_data="buy_detective")],
        [InlineKeyboardButton(text="🏆 Купити Досягнення (250 Сімок)", callback_data="buy_achievement_pack")],
        [InlineKeyboardButton(text="🔙 Назад", callback_data="economy_back_to_settings")]
    ])
    await callback.message.edit_text(
        text="🛒 **Магазин бонусів 7-В класу**\n\n💰 Твій баланс: **" + str(bal) + " Сімок** 🪙\n📊 _З кожної покупки стягується комісія 30% на користь адміністрації._",
        reply_markup=kb,
        parse_mode="Markdown"
    )

@router.callback_query(F.data.startswith("buy_"))
async def process_buy_item(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    item = callback.data.replace("buy_", "")
    prices = {"shpora": 50, "antimut": 100, "customtag": 150, "detective": 200, "achievement_pack": 250}
    price = prices.get(item, 999)

    cur_bal = USER_BALANCES.get(user_id, 0)
    if cur_bal < price:
        await callback.message.answer("❌ Тобі не вистачає Сімок! Потрібно: " + str(price) + " 🪙.")
        return

    USER_BALANCES.update({user_id: cur_bal - price})
    tax = int(price * 0.3)
    USER_BALANCES.update({OWNER_ID: USER_BALANCES.get(OWNER_ID, 0) + tax})
    for l4_id in ADMIN_L4_IDS:
        if l4_id != OWNER_ID:
            USER_BALANCES.update({l4_id: USER_BALANCES.get(l4_id, 0) + tax})
    save_db()

    if item == "shpora":
        USER_ITEMS.setdefault(user_id, []).append("shpora")
        await callback.message.answer("🃏 **Купівля успішна!** Придбано Шпаргалку.\n💸 Комісія адміністрації: **" + str(tax) + " Сімок**!", parse_mode="Markdown")
    elif item == "antimut":
        USER_ITEMS.setdefault(user_id, []).append("antimut")
        await callback.message.answer("🛡️ **Купівля успішна!** Придбано Анти-Мут.\n💸 Комісія адміністрації: **" + str(tax) + " Сімок**!", parse_mode="Markdown")
    elif item == "customtag":
        await callback.message.answer("🏷️ **Купівля успішна!** Сплачено комісію " + str(tax) + " 🪙.\nВведіть текст вашого тегу (до 15 символів):", parse_mode="Markdown")
        await state.set_state(BotStates.waiting_for_custom_tag)
    elif item == "detective":
        agent_name = USER_TELEGRAM_NAMES.get(CURRENT_SECRET_AGENT_ID, "Макар")
        first_letter = agent_name[0] if agent_name else "М"
        await callback.message.answer("🕵️‍♂️ **Детектива найнято!**\n🔍 Підказка: Ім'я Шпигуна дня починається на літеру **'" + str(first_letter) + "'**!", parse_mode="Markdown")
    elif item == "achievement_pack":
        await callback.message.answer("💸 **250 Сімок зарезервовано!**\n\n✍️ Введіть текст досягнення (з емодзі), яке ви хочете отримати:", parse_mode="Markdown")
        await state.set_state(BotStates.admin_input_achievement)
        await state.update_data(buyer_user_id=user_id, buyer_tax=tax)

@router.message(BotStates.waiting_for_custom_tag)
async def process_save_custom_tag(message: Message, state: FSMContext):
    if len(message.text.strip()) > 15:
        await message.answer("❌ Задовгий тег! Максимум 15 символів.")
        return
    clean_tag = message.text.strip().replace("[", "").replace("]", "")
    USER_CUSTOM_TAGS.update({message.from_user.id: clean_tag})
    save_db()
    await message.answer("✅ Встановлено тег: `[" + str(clean_tag) + "]` 🏷️!", parse_mode="Markdown")
    await state.clear()

@router.callback_query(F.data.startswith("buyach_"))
async def process_macar_shop_moderation(callback: CallbackQuery):
    if callback.from_user.id != OWNER_ID:
        return
    parts = callback.data.split("_")
    action, buyer_id, tax = parts[1], int(parts[2]), int(parts[3])
    ach_text = PENDING_ACHIEVS.get(buyer_id, "🏆 Нове досягнення")
    u_name = USER_TELEGRAM_NAMES.get(buyer_id, "Учень")

    if action == "approve":
        USER_ACHIEVEMENTS.setdefault(u_name, []).append(ach_text)
        USER_BALANCES.update({OWNER_ID: USER_BALANCES.get(OWNER_ID, 0) + tax})
        save_db()
        try:
            await bot.send_message(chat_id=buyer_id, text="🎉 **Адміністратор схвалив твою покупку!** Досягнення «" + str(ach_text) + "» додано у профіль!", parse_mode="Markdown")
        except Exception:
            pass
        await callback.message.edit_text("🟢 **Схвалено!** Досягнення видано учню " + str(u_name) + " (+" + str(tax) + " 🪙 комісії).", parse_mode="Markdown")
    elif action == "reject":
        USER_BALANCES.update({buyer_id: USER_BALANCES.get(buyer_id, 0) + 250})
        save_db()
        try:
            await bot.send_message(chat_id=buyer_id, text="❌ **Запит на досягнення відхилено!** 250 Сімок повернуто на баланс.", parse_mode="Markdown")
        except Exception:
            pass
        await callback.message.edit_text("❌ **Запит відхилено.** 250 Сімок повернуто учню.", parse_mode="Markdown")

@router.message(F.text.startswith("/pay"))
async def universal_pay_command(message: Message):
    args = message.text.split()
    if len(args) < 3:
        await message.answer("⚠️ **Формат:** `/pay @username_або_ID сума коментар`", parse_mode="Markdown")
        return
    target_raw = args[1].strip()
    try:
        amount = int(args[2])
    except ValueError:
        await message.answer("❌ Сума має бути цілим числом!")
        return
    if amount <= 0:
        await message.answer("❌ Сума має бути більшою за 0!")
        return
    sender_id = message.from_user.id
    if sender_id != OWNER_ID and USER_BALANCES.get(sender_id, 0) < amount:
        await message.answer("❌ Недостатньо Сімок! Твій баланс: " + str(USER_BALANCES.get(sender_id, 0)) + " 🪙.")
        return
    target_id = int(target_raw) if target_raw.isdigit() else USER_USERNAMES.get(target_raw.lower(), 0)
    if target_id == 0:
        await message.answer("❌ Користувача `" + str(target_raw) + "` не знайдено!", parse_mode="Markdown")
        return
    if target_id == sender_id:
        await message.answer("🧠 Не можна переказувати Сімки самому собі!")
        return
    comment = " ".join(args[3:]) if len(args) > 3 else "Без коментаря"
    if sender_id != OWNER_ID:
        USER_BALANCES.update({sender_id: USER_BALANCES.get(sender_id, 0) - amount})
    USER_BALANCES.update({target_id: USER_BALANCES.get(target_id, 0) + amount})
    save_db()
    sender_name = USER_TELEGRAM_NAMES.get(sender_id, "Учень")
    await message.answer("💸 **Переказ успішний!** Відправлено **" + str(amount) + " Сімок** для `" + str(target_raw) + "`.\n💬 Коментар: _" + str(comment) + "_", parse_mode="Markdown")
    try:
        await bot.send_message(chat_id=target_id, text="🎁 **Тобі надійшов переказ!**\n👤 Від: **" + str(sender_name) + "**\n🪙 Сума: **+" + str(amount) + " Сімок**\n💬 Повідомлення: _" + str(comment) + "_", parse_mode="Markdown")
    except Exception:
        pass

@router.message(F.text.startswith("/give_coins"))
async def admin_give_coins(message: Message):
    if message.from_user.id != OWNER_ID and message.from_user.id not in ADMIN_L4_IDS:
        return
    args = message.text.split()
    if len(args) < 3:
        await message.answer("⚠️ **Формат:** `/give_coins @username_або_ID сума`", parse_mode="Markdown")
        return
    target_raw = args[1].strip()
    try:
        amount = int(args[2])
    except ValueError:
        await message.answer("❌ Сума має бути цілим числом!")
        return
    target_id = OWNER_ID if target_raw.lower() == "me" else (int(target_raw) if target_raw.isdigit() else USER_USERNAMES.get(target_raw.lower(), 0))
    if target_id == 0:
        await message.answer("❌ Користувача `" + str(target_raw) + "` не знайдено! Потрібно, щоб учень натиснув `/start`.", parse_mode="Markdown")
        return
    USER_BALANCES.update({target_id: USER_BALANCES.get(target_id, 0) + amount})
    save_db()
    await message.answer("🪙 **Нараховано!** Баланс `" + str(target_raw) + "` поповнено на **+" + str(amount) + " Сімок**!", parse_mode="Markdown")
    try:
        await bot.send_message(chat_id=target_id, text="🎁 **Бонус від адміністрації!** Тобі нараховано **+" + str(amount) + " Сімок** 🪙!", parse_mode="Markdown")
    except Exception:
        pass
@router.message(F.text == "🔊 Чат класу")
async def enter_class_chat(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if not has_access(user_id): return
    if user_id in BANNED_USERS:
        await message.answer("🛑 Ви заблоковані в чаті класу.")
        return
    u_name = USER_TELEGRAM_NAMES.get(user_id, message.from_user.first_name or "Учень")
    CHAT_REGISTERED_USERS[user_id] = u_name
    await state.set_state(BotStates.user_in_chat_window)
    await message.answer(
        "💬 **Ви увійшли в Чат 7-В класу!**\nУчасників онлайн: **" + str(len(CHAT_REGISTERED_USERS)) + "**\n\n"
        "Пишіть повідомлення або киньте виклик на дуель: `/duel @username сума` ⚔️",
        reply_markup=get_chat_exit_menu(),
        parse_mode="Markdown"
    )

@router.message(F.text == "🚪 Вийти з чату")
async def exit_class_chat(message: Message, state: FSMContext):
    CHAT_REGISTERED_USERS.pop(message.from_user.id, None)
    await state.clear()
    await message.answer("🚪 Ви вийшли з чату класу.", reply_markup=get_main_menu(message.from_user.id))

@router.message(BotStates.user_in_chat_window)
async def process_live_chat_message(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if message.text == "🚪 Вийти з чату" or user_id in BANNED_USERS: return
    if user_id in MUTED_USERS and datetime.now().timestamp() < MUTED_USERS[user_id]:
        await message.answer("🤫 **У вас МУТ!** Ви тимчасово не можете писати в чат.", parse_mode="Markdown")
        return

    sender_name = CHAT_REGISTERED_USERS.get(user_id, USER_TELEGRAM_NAMES.get(user_id, "Учень"))

    if message.text.startswith("/duel"):
        args = message.text.split()
        if len(args) < 3:
            await message.answer("⚠️ **Формат дуелі:** `/duel @username сума`", parse_mode="Markdown")
            return
        target_username = args[1].lower()
        try:
            duel_amount = int(args[2])
        except ValueError:
            await message.answer("❌ Сума має бути цілим числом!")
            return
        if duel_amount <= 0:
            await message.answer("❌ Сума має бути більшою за 0!")
            return
        if user_id != OWNER_ID and USER_BALANCES.get(user_id, 0) < duel_amount:
            await message.answer("❌ Недостатньо Сімок! Баланс: " + str(USER_BALANCES.get(user_id, 0)) + " 🪙.")
            return
        target_id = USER_USERNAMES.get(target_username, 0)
        if target_id == 0:
            await message.answer("❌ Учня `" + str(target_username) + "` не знайдено! Він має натиснути `/start`.", parse_mode="Markdown")
            return
        if target_id == user_id:
            await message.answer("🧠 Не можна викликати на дуель самого себе!")
            return

        if user_id != OWNER_ID:
            USER_BALANCES.update({user_id: USER_BALANCES.get(user_id, 0) - duel_amount})
        ACTIVE_DUELS[target_id] = {"challenger_id": user_id, "challenger_name": sender_name, "bet": duel_amount}
        duel_kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="⚔️ Прийняти виклик (" + str(duel_amount) + " Сімок)", callback_data="acceptduel_" + str(target_id))]
        ])
        for t_id in list(CHAT_REGISTERED_USERS.keys()):
            try:
                await bot.send_message(
                    chat_id=t_id,
                    text="🚨 **ВИКЛИК НА ДУЕЛЬ!**\n\n👤 **" + str(sender_name) + "** викликає **" + str(target_username) + "** на ставку **" + str(duel_amount) + " Сімок**! ⚔️",
                    reply_markup=duel_kb,
                    parse_mode="Markdown"
                )
            except Exception:
                pass
        return

    tag = USER_CUSTOM_TAGS.get(user_id, "")
    prefix = "[" + str(tag) + "] " if tag else ""
    for t_id in list(CHAT_REGISTERED_USERS.keys()):
        if t_id != user_id:
            try:
                await bot.send_message(chat_id=t_id, text="💬 **" + prefix + str(sender_name) + ":** " + str(message.text), parse_mode="Markdown")
            except Exception:
                pass

@router.callback_query(F.data.startswith("acceptduel_"))
async def process_accept_duel(callback: CallbackQuery):
    target_id = callback.from_user.id
    req_id = int(callback.data.replace("acceptduel_", ""))
    if req_id != target_id or target_id not in ACTIVE_DUELS:
        return
    duel = ACTIVE_DUELS.pop(target_id)
    c_id, c_name, bet = duel["challenger_id"], duel["challenger_name"], duel["bet"]
    if target_id != OWNER_ID and USER_BALANCES.get(target_id, 0) < bet:
        if c_id != OWNER_ID:
            USER_BALANCES.update({c_id: USER_BALANCES.get(c_id, 0) + bet})
        return
    if target_id != OWNER_ID:
        USER_BALANCES.update({target_id: USER_BALANCES.get(target_id, 0) - bet})
    t_name = USER_TELEGRAM_NAMES.get(target_id, "Учень")

    r1, r2 = random.randint(1, 6), random.randint(1, 6)
    while r1 == r2:
        r2 = random.randint(1, 6)
    pool = bet * 2
    if r1 > r2:
        USER_BALANCES.update({c_id: USER_BALANCES.get(c_id, 0) + pool})
        w_name, l_name = c_name, t_name
    else:
        USER_BALANCES.update({target_id: USER_BALANCES.get(target_id, 0) + pool})
        w_name, l_name = t_name, c_name
    save_db()

    res = "⚔️ **ДУЕЛЬ ЗАВЕРШЕНА!**\n\n👑 **Переможець:** " + str(w_name) + " (" + str(max(r1, r2)) + " 🎲)\n📉 **Програв:** " + str(l_name) + " (" + str(min(r1, r2)) + " 🎲)\n💰 Виграш: **+" + str(pool) + " Сімок** 🪙!"
    for chat_uid in list(CHAT_REGISTERED_USERS.keys()):
        try:
            await bot.send_message(chat_id=chat_uid, text=res, parse_mode="Markdown")
        except Exception:
            pass

@router.message(F.text == "🛠️ Admin Panel")
async def handle_admin_panel(message: Message):
    user_id = message.from_user.id
    all_admins = set(SUPER_ADMIN_IDS + ADMIN_L4_IDS + MODERATOR_IDS + STAROSTA_IDS + HW_ASSISTANT_IDS)
    if user_id in all_admins or user_id == TEACHER_CHAT_ID:
        await message.answer("🛠️ **Панель Адміністратора:**", reply_markup=get_admin_menu_keyboard(user_id), parse_mode="Markdown")


@router.callback_query(F.data == "admin_add_hw")
async def admin_choose_hw_subj(callback: CallbackQuery):
    await callback.message.edit_text("📝 **Оберіть предмет для зміни ДЗ:**", reply_markup=get_subjects_menu("edithw"), parse_mode="Markdown")

@router.callback_query(F.data.startswith("edithw_"))
async def admin_input_hw_prompt(callback: CallbackQuery, state: FSMContext):
    subj = callback.data.replace("edithw_", "")
    await state.update_data(edit_subj=subj)
    await state.set_state(BotStates.waiting_for_hw_text)
    await callback.message.answer("✍️ Введіть нове ДЗ для предмета **" + str(SUBJECT_NAMES.get(subj)) + "**:", parse_mode="Markdown")

@router.message(BotStates.waiting_for_hw_text)
async def admin_save_hw_text(message: Message, state: FSMContext):
    data = await state.get_data()
    subj = data.get("edit_subj")
    HOMEWORK_DATA[subj] = message.text
    save_db()
    await state.clear()
    await message.answer("✅ ДЗ для **" + str(SUBJECT_NAMES.get(subj)) + "** успішно оновлено!", reply_markup=get_main_menu(message.from_user.id), parse_mode="Markdown")

@router.callback_query(F.data == "admin_edit_sch")
async def admin_choose_sch_day(callback: CallbackQuery):
    await callback.message.edit_text("🗓️ **Оберіть день тижня для зміни розкладу:**", reply_markup=get_days_menu("editsch"), parse_mode="Markdown")

@router.callback_query(F.data.startswith("editsch_"))
async def admin_input_sch_prompt(callback: CallbackQuery, state: FSMContext):
    day = callback.data.replace("editsch_", "")
    await state.update_data(edit_day=day)
    await state.set_state(BotStates.waiting_for_schedule_text)
    await callback.message.answer("✍️ Введіть новий розклад на **" + str(DAY_NAMES.get(day)) + "**:", parse_mode="Markdown")

@router.message(BotStates.waiting_for_schedule_text)
async def admin_save_sch_text(message: Message, state: FSMContext):
    data = await state.get_data()
    day = data.get("edit_day")
    SCHEDULE_DATA[day] = "📅 **" + str(DAY_NAMES.get(day)) + ":**\n" + str(message.text)
    save_db()
    await state.clear()
    await message.answer("✅ Розклад на **" + str(DAY_NAMES.get(day)) + "** збережено!", reply_markup=get_main_menu(message.from_user.id), parse_mode="Markdown")

@router.callback_query(F.data == "admin_add_important")
async def admin_imp_prompt(callback: CallbackQuery, state: FSMContext):
    await state.set_state(BotStates.waiting_for_important_text)
    await callback.message.answer("📌 Введіть текст важливого оголошення для класу:")

@router.message(BotStates.waiting_for_important_text)
async def admin_save_imp(message: Message, state: FSMContext):
    global IMPORTANT_ANNOUNCEMENT
    IMPORTANT_ANNOUNCEMENT = "📌 **Важливе оголошення:**\n\n" + str(message.text)
    save_db()
    await state.clear()
    await message.answer("✅ Важливе оголошення оновлено!", reply_markup=get_main_menu(message.from_user.id))

@router.callback_query(F.data == "admin_edit_books")
async def admin_books_prompt(callback: CallbackQuery, state: FSMContext):
    await state.set_state(BotStates.waiting_for_books_text)
    await callback.message.answer("📚 Введіть додаткову нотатку до розділу «Книги»:")

@router.message(BotStates.waiting_for_books_text)
async def admin_save_books(message: Message, state: FSMContext):
    global BOOKS_DATA
    BOOKS_DATA = message.text
    save_db()
    await state.clear()
    await message.answer("✅ Інформацію в розділі «Книги» оновлено!", reply_markup=get_main_menu(message.from_user.id))

@router.callback_query(F.data == "admin_mark_attendance")
async def admin_att_prompt(callback: CallbackQuery, state: FSMContext):
    await state.set_state(BotStates.waiting_for_absence_info)
    await callback.message.answer("📋 Введіть список відсутніх сьогодні (наприклад: `Іванов, Петренко — хвороба`):", parse_mode="Markdown")

@router.message(BotStates.waiting_for_absence_info)
async def admin_save_att(message: Message, state: FSMContext):
    ABSENT_TODAY_LIST.clear()
    ABSENT_TODAY_LIST.append(message.text)
    await state.clear()
    await message.answer("✅ Список відсутніх збережено! Тепер його можна відправити вчителю.", reply_markup=get_main_menu(message.from_user.id))

@router.callback_query(F.data == "admin_send_report")
async def admin_send_att_report(callback: CallbackQuery):
    report_body = "\n".join(ABSENT_TODAY_LIST) if ABSENT_TODAY_LIST else "Усі учні присутні на уроках! ✅"
    today_str = datetime.now(ZoneInfo("Europe/Kiev")).strftime("%d.%m.%Y")
    report_text = "📊 **Звіт про відвідуваність 7-В класу (" + str(today_str) + "):**\n\n" + str(report_body)
    if TEACHER_CHAT_ID != 0:
        try:
            await bot.send_message(chat_id=TEACHER_CHAT_ID, text=report_text, parse_mode="Markdown")
            await callback.message.answer("📤 **Звіт успішно надіслано класному керівнику!**", parse_mode="Markdown")
            return
        except Exception:
            pass
    await callback.message.answer("⚠️ Класний керівник ще не запускав бота (`/start`), ось сформований звіт:\n\n" + str(report_text), parse_mode="Markdown")

@router.callback_query(F.data == "admin_toggle_test")
async def admin_toggle_test_mode(callback: CallbackQuery):
    global IS_TESTING_MODE
    if callback.from_user.id != OWNER_ID: return
    IS_TESTING_MODE = not IS_TESTING_MODE
    await callback.message.edit_reply_markup(reply_markup=get_admin_menu_keyboard(OWNER_ID))

@router.message(BotStates.admin_input_achievement)
async def process_buyer_ach_text(message: Message, state: FSMContext):
    data = await state.get_data()
    buyer_id = data.get("buyer_user_id")
    tax = data.get("buyer_tax", 75)
    ach_text = message.text.strip()
    PENDING_ACHIEVS[buyer_id] = ach_text
    await state.clear()
    u_name = USER_TELEGRAM_NAMES.get(buyer_id, "Учень")
    mod_kb = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="✅ Схвалити", callback_data="buyach_approve_" + str(buyer_id) + "_" + str(tax)),
        InlineKeyboardButton(text="❌ Відхилити", callback_data="buyach_reject_" + str(buyer_id) + "_" + str(tax))
    ]])
    await message.answer("⏳ **Запит на досягнення відправлено адміністратору на перевірку!**", parse_mode="Markdown")
    try:
        await bot.send_message(
            chat_id=OWNER_ID,
            text="🏆 **Запит на покупку досягнення!**\n👤 Учень: **" + str(u_name) + "**\n🎖️ Текст: «" + str(ach_text) + "»",
            reply_markup=mod_kb,
            parse_mode="Markdown"
        )
    except Exception:
        pass

@router.message(F.text.startswith("/help") | F.text.startswith("/commands"))
async def show_all_commands(message: Message, state: FSMContext):
    await state.clear()
    user_id = message.from_user.id
    help_text = (
        "📋 **СПИСОК ДОСТУПНИХ КОМАНД БОТА «ХЕЛПЕР»:**\n\n"
        "👤 **Основні команди:**\n"
        "• `/start` — Запустити головне меню бота\n"
        "• `/help` — Показати список усіх команд\n\n"
        "💸 **Економіка та перекази:**\n"
        "• `/pay @username сума коментар` — Переказати Сімки однокласнику\n\n"
        "⚔️ **Команди всередині «🔊 Чату класу»:**\n"
        "• `/duel @username сума` — Викликати на дуель на Сімки\n"
    )
    if user_id == OWNER_ID or user_id in ADMIN_L4_IDS:
        help_text += (
            "\n👑 **Команди Розробника та Адміністратора:**\n"
            "• `/give_coins @username_або_ID сума` — Видати Сімки\n"
            "• `/test_bd Ім'я` — Тест привітання з Днем народження\n"
        )
    await message.answer(help_text, parse_mode="Markdown")

@router.message(F.text.startswith("/test_bd"))
async def test_birthday_command(message: Message, state: FSMContext):
    await state.clear()
    if message.from_user.id != OWNER_ID:
        return
    args = message.text.split(maxsplit=1)
    person_name = args[1].strip() if len(args) > 1 else "Макар"
    target_id = 0
    for username, u_name in USER_USERNAMES_TEXT.items():
        if u_name.lower() == person_name.lower() or person_name.lower() in u_name.lower():
            target_id = USER_USERNAMES.get(username.lower(), 0)
            break
    if person_name.lower() == "макар":
        target_id = OWNER_ID

    if target_id > 0:
        USER_BALANCES.update({target_id: USER_BALANCES.get(target_id, 0) + 200})
        save_db()
        try:
            await bot.send_message(
                chat_id=target_id,
                text="🎂🎉 **З ДНЕМ НАРОДЖЕННЯ, " + str(person_name).upper() + "!** 🎉🎂\n\n"
                     "Весь клас та адміністрація бота вітають тебе зі святом! Бажаємо легких контрольних, крутих оцінок, побільше вільного часу та топового настрою!\n\n"
                     "🎁 **Подарунок від бота:** +200 Сімок 🪙 вже зараховано на твій баланс!",
                parse_mode="Markdown"
            )
            await message.answer("✅ Тестове привітання та +200 Сімок надіслано для **" + str(person_name) + "**!", parse_mode="Markdown")
        except Exception:
            await message.answer("⚠️ Не вдалося написати в ЛС для **" + str(person_name) + "**.", parse_mode="Markdown")
    else:
        await message.answer("⚠️ ID для **" + str(person_name) + "** не знайдено в базі (учень ще не натискав `/start`).", parse_mode="Markdown")
    await message.answer("🥳🎂 **Сьогодні святкує День народження: " + str(person_name) + "!**\n\nНе забудьте привітати в чаті! Імениннику вже нараховано святковий бонус від бота! 🎉", parse_mode="Markdown")

async def cron_birthday_congratulations():
    last_date = ""
    while True:
        now_ua = datetime.now(ZoneInfo("Europe/Kiev"))
        today_str = now_ua.strftime("%d.%m")
        if now_ua.hour == 8 and now_ua.minute == 30 and last_date != today_str:
            last_date = today_str
            if today_str in BIRTHDAYS_DB:
                people = BIRTHDAYS_DB[today_str]
                for p_name in people:
                    target_id = 0
                    for username, u_name in USER_USERNAMES_TEXT.items():
                        if u_name == p_name or p_name in u_name:
                            target_id = USER_USERNAMES.get(username.lower(), 0)
                            break
                    if p_name == "Макар":
                        target_id = OWNER_ID
                    if target_id > 0:
                        USER_BALANCES.update({target_id: USER_BALANCES.get(target_id, 0) + 200})
                        try:
                            await bot.send_message(
                                chat_id=target_id,
                                text="🎂🎉 **З ДНЕМ НАРОДЖЕННЯ, " + str(p_name).upper() + "!** 🎉🎂\n\n"
                                     "Весь клас та адміністрація бота вітають тебе зі святом! Бажаємо легких контрольних, крутих оцінок, побільше вільного часу та топового настрою!\n\n"
                                     "🎁 **Подарунок від бота:** +200 Сімок 🪙 вже зараховано на твій баланс!",
                                parse_mode="Markdown"
                            )
                        except Exception:
                            pass
                save_db()
                chat_msg = "🥳🎂 **Сьогодні святкує День народження: " + ", ".join(people) + "!**\n\nНе забудьте привітати в чаті! Імениннику вже нараховано святковий бонус від бота! 🎉"
                for uid in list(CHAT_REGISTERED_USERS.keys()):
                    try:
                        await bot.send_message(chat_id=uid, text=chat_msg, parse_mode="Markdown")
                    except Exception:
                        pass
        await asyncio.sleep(25)

async def handle_health_check(request):
    return web.Response(text="Helper Bot 7-V is running!", status=200)

async def run_web_server():
    app = web.Application()
    app.router.add_get("/", handle_health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

async def self_ping_task():
    url = os.environ.get("RENDER_EXTERNAL_URL", "")
    while True:
        await asyncio.sleep(600)
        if url:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.get(url):
                        pass
            except Exception:
                pass

async def main():
    logging.basicConfig(level=logging.INFO)
    load_db()
    dp.include_router(router)
    asyncio.create_task(self_ping_task())
    asyncio.create_task(cron_birthday_congratulations())
    try:
        await bot.delete_webhook(drop_pending_updates=True)
        await bot.set_my_commands([
            BotCommand(command="start", description="🏠 Головне меню"),
            BotCommand(command="help", description="📋 Список усіх команд"),
            BotCommand(command="pay", description="💸 Переказати Сімки"),
            BotCommand(command="duel", description="⚔️ Викликати на дуель")
        ])
        await asyncio.gather(run_web_server(), dp.start_polling(bot))
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
