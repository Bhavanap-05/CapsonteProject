import sqlite3

conn = sqlite3.connect("users.db", check_same_thread=False)
c = conn.cursor()

def create_table():
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (username TEXT, password TEXT, role TEXT)''')

def register_user(username, password, role):
    c.execute("INSERT INTO users VALUES (?, ?, ?)",
              (username, password, role))
    conn.commit()

def login_user(username, password):
    c.execute("SELECT * FROM users WHERE username=? AND password=?",
              (username, password))
    return c.fetchone()
