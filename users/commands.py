from telebot.types import Message, BotCommand
from data.loader import bot, db
from Keyboards.default import main_default, admin_panel, Admin_panel_buttons
from database import database
from Keyboards.inline import make_inline_buttons


bot.set_my_commands(commands=[
    BotCommand("start", "botni ishga tushurish")
])

@bot.message_handler(commands=['start'])
def reaction_to_start(message:Message):
    chat_id = message.chat.id
    full_name = message.from_user.full_name
    bot.send_message(chat_id, f"Assalomu alaykum {full_name}! Bizning botimizdan foydalanayotganingizdan xursandmiz!!!",
                     reply_markup=main_default())

@bot.message_handler(func=lambda message: message.text == "Admin panel")
def reaction_to_admin_panel(message:Message):
    chat_id = message.chat.id
    full_name = message.from_user.full_name
    bot.send_message(chat_id, f"Yaxshi {full_name}! Siz Admin panelidan foydalanib quyidagi amallarni bajarishingiz mumkin: ", reply_markup=admin_panel())

# -------------------------------------------------------------------------------------------------------------->
# Genre ga oid
@bot.message_handler(func= lambda message: message.text in Admin_panel_buttons)
def reaction_to_add_genre(message:Message):
    genre_id = message.message_id
    chat_id = message.chat.id
    Added_genres = []
    if message.text == "Add genre":
     msg = bot.send_message(chat_id, "Genre nomini kiriting: ")
     db.add_genre(msg)
     bot.send_message(chat_id, "Muvafaqqiyatli bajarildi!", reply_markup=admin_panel())
     Added_genres.append(db.add_genre(msg))
    elif message.text == "Update genre":
        msg = bot.send_message(chat_id, "Qaysi genre nomini o'zgartirmoqchisiz: ", reply_markup=make_inline_buttons(Added_genres))
        db.update_genre(genre_id, msg)
        bot.send_message(chat_id, "Muvafaqqiyatli bajarildi!", reply_markup=admin_panel())
    elif message.text == "Remove genre":
        msg = bot.send_message(chat_id, "Siz qaysi genre turini o'chirib yubormoqchisiz: ", reply_markup=make_inline_buttons(Added_genres))
        db.remove_genre(msg)
        bot.send_message(chat_id, "Muvafaqqiyatli bajarildi!", reply_markup=admin_panel())
# ------------------------------------------------------------->
# Book ga oid
@bot.message_handler(func= lambda message: message.text in Admin_panel_buttons)
def reaction_to_book(message:Message):
    genre_id = message.message_id
    chat_id = message.chat.id
    Added_books = []
    if message.text == "Add book":
     msg = bot.send_message(chat_id, "Kitob nomini kiriting: ")
     db.add_book(msg)
     Added_books.append(db.add_book(msg))
    if message.text == "Update book":
        msg = bot.send_message(chat_id, "Qaysi genre nomini o'zgartirmoqchisiz: ", reply_markup=make_inline_buttons(Added_books))
        db.update_book(genre_id, msg)
    elif message.text == "Remove book":
        msg = bot.send_message(chat_id, "Siz qaysi kitobni o'chirib yubormoqchisiz: ", reply_markup=make_inline_buttons(Added_books))
        db.remove_book(msg)
# -------------------------------------------------------------------->
@bot.message_handler(func=lambda message: message.text == "Back")
def reaction_to_back(message:Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, f"Siz quyidagi sahifadasiz:",  reply_markup=main_default())
# -------------------------------------------------------------------->
# Mavjud janrlar ga oid
@bot.message_handler(func=lambda message: message.text == "Mavjud janrlar")
def reaction_to_mavjud_janrlar(message: Message):
    chat_id = message.migrate_to_chat_id
    bot.send_message(chat_id, "Sizning so'rovingizga ko'ra: ", reply_markup=make_inline_buttons(db.get_all_books()))
