from telebot.types import Message, BotCommand
from data.loader import bot, db
from Keyboards.default import main_default, admin_panel
from Keyboards.inline import make_inline_buttons

GENRE_BUTTONS = ["Add genre", "Update genre", "Remove genre"]
BOOK_BUTTONS = ["Add book", "Update book", "Remove book"]

bot.set_my_commands([
    BotCommand("start", "Botni ishga tushurish")
])

@bot.message_handler(commands=['start'])
def reaction_to_start(message: Message):
    bot.send_message(
        message.chat.id,
        f"Assalomu alaykum {message.from_user.full_name}! Botimizdan foydalanayotganingizdan xursandmiz!",
        reply_markup=main_default()
    )

@bot.message_handler(func=lambda message: message.text == "Admin panel")
def show_admin_panel(message: Message):
    bot.send_message(message.chat.id, f"Xush kelibsiz {message.from_user.full_name}! Admin paneldan foydalanishingiz mumkin:", reply_markup=admin_panel())

@bot.message_handler(func=lambda message: message.text in GENRE_BUTTONS)
def handle_genre_actions(message: Message):
    if message.text == "Add genre":
        msg = bot.send_message(message.chat.id, "Genre nomini kiriting:")
        db.add_book(msg)
        bot.register_next_step_handler(msg, process_add_genre(message))

    elif message.text == "Update genre":
        genres = [g[0] for g in db.get_all_genres()]
        msg = bot.send_message(message.chat.id, "Qaysi genre nomini o'zgartirmoqchisiz:", reply_markup=make_inline_buttons(genres))
        bot.register_next_step_handler(msg, process_update_genre_old(message))

    elif message.text == "Remove genre":
        genres = [g[0] for g in db.get_all_genres()]
        msg = bot.send_message(message.chat.id, "Qaysi genre o‘chiriladi?", reply_markup=make_inline_buttons(genres))
        bot.register_next_step_handler(msg, process_remove_genre(message))

def process_add_genre(message: Message):
    db.add_genre(message.text)
    bot.send_message(message.chat.id, "Janr muvaffaqiyatli qo‘shildi!", reply_markup=admin_panel())

def process_update_genre_old(message: Message):
    old_name = message.text
    msg = bot.send_message(message.chat.id, "Yangi nomni kiriting:")
    bot.register_next_step_handler(msg, process_update_genre_new, old_name)

def process_update_genre_new(message: Message, old_name):
    db.update_genre(old_name, message.text)
    bot.send_message(message.chat.id, "Janr muvaffaqiyatli yangilandi!", reply_markup=admin_panel())

def process_remove_genre(message: Message):
    db.remove_genre(message.text)
    bot.send_message(message.chat.id, "Janr muvaffaqiyatli o‘chirildi!", reply_markup=admin_panel())

@bot.message_handler(func=lambda message: message.text in BOOK_BUTTONS)
def handle_book_actions(message: Message):
    if message.text == "Add book":
        msg = bot.send_message(message.chat.id, "Kitob nomini kiriting:")
        bot.register_next_step_handler(msg, process_add_book(message))

    elif message.text == "Update book":
        books = [b[0] for b in db.get_all_books()]
        msg = bot.send_message(message.chat.id, "Qaysi kitob nomini o‘zgartirmoqchisiz:", reply_markup=make_inline_buttons(books))
        bot.register_next_step_handler(msg, process_update_book_old(message))

    elif message.text == "Remove book":
        books = [b[0] for b in db.get_all_books()]
        msg = bot.send_message(message.chat.id, "Qaysi kitob o‘chiriladi?", reply_markup=make_inline_buttons(books))
        bot.register_next_step_handler(msg, process_remove_book(message))

def process_add_book(message: Message):
    db.add_book(message.text)
    bot.send_message(message.chat.id, "Kitob muvaffaqiyatli qo‘shildi!", reply_markup=admin_panel())

def process_update_book_old(message: Message):
    old_title = message.text
    msg = bot.send_message(message.chat.id, "Yangi kitob nomini kiriting:")
    bot.register_next_step_handler(msg, process_update_book_new, old_title)

def process_update_book_new(message: Message, old_title):
    db.update_book(old_title, message.text)
    bot.send_message(message.chat.id, "Kitob muvaffaqiyatli yangilandi!", reply_markup=admin_panel())

def process_remove_book(message: Message):
    db.remove_book(message.text)
    bot.send_message(message.chat.id, "Kitob muvaffaqiyatli o‘chirildi!", reply_markup=admin_panel())

@bot.message_handler(func=lambda message: message.text == "Back")
def reaction_to_back(message: Message):
    bot.send_message(message.chat.id, "Siz asosiy sahifadasiz:", reply_markup=main_default())

@bot.message_handler(func=lambda message: message.text == "Mavjud janrlar")
def show_all_genres(message: Message):
    genres = [g[0] for g in db.get_all_genres()]
    bot.send_message(message.chat.id, "Mavjud janrlar:", reply_markup=make_inline_buttons(genres))

@bot.message_handler(func=lambda message: message.text == "Mavjud kitoblar")
def show_all_books(message: Message):
    books = [b[0] for b in db.get_all_books()]
    bot.send_message(message.chat.id, "Mavjud kitoblar:", reply_markup=make_inline_buttons(books))
# -------------------------------------------------------------------->
