from telebot.types import KeyboardButton, ReplyKeyboardMarkup


def main_default():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton("Admin panel")
    btn2 = KeyboardButton("Mavjud janrlar")
    btn3 = KeyboardButton("Mavjud kiitoblar")
    markup.add(btn1, btn2, btn3)
    return markup

def admin_panel():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = KeyboardButton("Add genre")
    btn2 = KeyboardButton("Add book")
    btn3 = KeyboardButton("Update genre")
    btn4 = KeyboardButton("Update book")
    btn5 = KeyboardButton("Remove genre")
    btn6 = KeyboardButton("Remove book")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
    btn7 = KeyboardButton("Back")
    markup.add(btn7)
    return markup


Admin_panel_buttons = ["Add genre", "Add book", "Update genre", "Update book", "Remove genre", "Remove book"]
