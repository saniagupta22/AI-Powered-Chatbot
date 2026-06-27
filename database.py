import sqlite3

def create_db():
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS logs(id INTEGER PRIMARY KEY AUTOINCREMENT, question TEXT, answerTEXT)""")
    conn.commit()
    conn.close()

def save_chat(question, answer):
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO logs(question, answer) VALUES(?, ?)", (question, answer))
    conn.commit()
    conn.close()