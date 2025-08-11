import sqlite3



class Database:
    def __init__(self, db_name: str = "main.db"):
        self.database = db_name

    def execute(self, sql, *args, commit: bool = False, fetchone: bool = False, fetchall: bool = False):
        with sqlite3.connect(self.database) as db:
            cursor = db.cursor()
            cursor.execute(sql, args)

            res = None
            if commit:
                db.commit()
            elif fetchone:
                res = cursor.fetchone()
            elif fetchall:
                res = cursor.fetchall()
        return res


    def create_table_genres(self):
        sql = '''CREATE TABLE IF NOT EXISTS genres(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )'''
        self.execute(sql, commit=True)

    def add_genre(self, name):
        sql = '''INSERT INTO genres (name) VALUES (?)'''
        self.execute(sql, name, commit=True)

    def remove_genre(self, genre_id):
        sql = '''DELETE FROM genres WHERE id = ?'''
        self.execute(sql, genre_id, commit=True)

    def update_genre(self, genre_id, new_name):
        sql = '''UPDATE genres SET name = ? WHERE id = ?'''
        self.execute(sql, new_name, genre_id, commit=True)

    def get_all_genres(self):
        sql = '''SELECT * FROM genres'''
        return self.execute(sql, fetchall=True)

    def create_table_books(self):
        sql = '''CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            price REAL,
            genre_id INTEGER,
            FOREIGN KEY (genre_id) REFERENCES genres(id) ON DELETE CASCADE
        )'''
        self.execute(sql, commit=True)

    def add_book(self, title, author, price, genre_id):
        sql = '''INSERT INTO books (title, author, price, genre_id) VALUES (?, ?, ?, ?)'''
        self.execute(sql, title, author, price, genre_id, commit=True)

    def remove_book(self, book_id):
        sql = '''DELETE FROM books WHERE id = ?'''
        self.execute(sql, book_id, commit=True)

    def update_book(self, book_id, title=None, author=None, price=None, genre_id=None):
        fields = []
        values = []
        if title:
            fields.append("title = ?")
            values.append(title)
        if author:
            fields.append("author = ?")
            values.append(author)
        if price:
            fields.append("price = ?")
            values.append(price)
        if genre_id:
            fields.append("genre_id = ?")
            values.append(genre_id)

        if fields:
            sql = f'''UPDATE books SET {", ".join(fields)} WHERE id = ?'''
            values.append(book_id)
            self.execute(sql, *values, commit=True)

    def get_all_books(self):
        sql = '''SELECT b.id, b.title, b.author, b.price, g.name as genre
                 FROM books b
                 LEFT JOIN genres g ON b.genre_id = g.id'''
        return self.execute(sql, fetchall=True)

