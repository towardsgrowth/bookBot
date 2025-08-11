from telebot.types import CallbackQuery
from data.loader import bot, db

@bot.callback_query_handlers(func= lambda call: call.data in db.get_all_books())
def reaction_to_books(call: CallbackQuery):
    chat_id = call.message.chat.id
    bot.send_message(chat_id, "Sizning so'rovingizga ko'ra")