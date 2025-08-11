from telebot.types import InlineKeyboardMarkup

def make_inline_buttons(buttons: list):
    markup = InlineKeyboardMarkup()
    for button in buttons:
        markup.add(button)
    return markup
