import sqlite3

class Database:
    def __init__(self, db_name: str = "main.db"):
        self.database = db_name

    def execute(self, sql, *args, commit: bool = False, fetchone: bool = False, fetchall: bool = False):
        with sqlite3.connect(self.database) as db:
            cursor = db.cursor()
            cursor.execute(sql, args)

            res = None
            if fetchone:
                res = cursor.fetchone()
            elif fetchall:
                res = cursor.fetchall()

            if commit:
                db.commit()
            return res

    # ---------------- Genres ---------------- #
    def create_table_genres(self):
        sql = '''
        CREATE TABLE IF NOT EXISTS genres(
            genre_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
        '''
        self.execute(sql, commit=True)

    def add_genre(self, name):
        sql = '''INSERT INTO genres (name) VALUES (?)'''
        self.execute(sql, name, commit=True)

    def remove_genre(self, name):
        sql = '''DELETE FROM genres WHERE name = ?'''
        self.execute(sql, name, commit=True)

    def update_genre(self, old_name, new_name):
        sql = '''UPDATE genres SET name = ? WHERE name = ?'''
        self.execute(sql, new_name, old_name, commit=True)

    def get_all_genres(self):
        sql = '''SELECT name FROM genres'''
        return self.execute(sql, fetchall=True)

    # ---------------- Books ---------------- #
    def create_table_books(self):
        sql = '''CREATE TABLE IF NOT EXISTS books(
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_title TEXT NOT NULL UNIQUE
            )
        '''
        self.execute(sql, commit=True)

    def add_book(self, book_name):
        sql = '''INSERT INTO books (book_title) VALUES (?)'''
        self.execute(sql, book_name, commit=True)

    def remove_book(self, book_name):
        sql = '''DELETE FROM books WHERE book_title = ?'''
        self.execute(sql, book_name, commit=True)

    def update_book(self, old_title, new_title):
        sql = '''UPDATE books SET book_title = ? WHERE book_title = ?'''
        self.execute(sql, new_title, old_title, commit=True)

    def get_all_books(self):
        sql = '''SELECT * FROM books'''
        return self.execute(sql, fetchall=True)

# ------------------------------------------------------------>
