from data.loader import bot, db
import users





if __name__ == '__main__':
    db.create_table_books()
    db.create_table_genres()
    bot.infinity_polling()