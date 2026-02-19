import sqlite3
from Models.User import User

class UserManager:

    @staticmethod
    def add_user(user):
        conn = sqlite3.connect("foodapp.db")
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (name, phone, email, password) VALUES (?, ?, ?, ?)",
                (user.Name, user.Phone, user.MailId, user.Password)
            )
            conn.commit()
            print("User registered successfully!")
        except sqlite3.IntegrityError:
            print("Email already exists!")

        conn.close()

    @staticmethod
    def find_user(mailid, pwd):
        conn = sqlite3.connect("foodapp.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (mailid, pwd)
        )

        result = cursor.fetchone()
        conn.close()

        if result:
            return User(result[1], result[2], result[3], result[4])

        return None



