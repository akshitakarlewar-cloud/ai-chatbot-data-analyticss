import sqlite3
import os

DB_NAME = "data/chatbot.db"
os.makedirs("data", exist_ok=True)

def connect():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = connect()
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS chat_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        role TEXT,
        message TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    conn.commit()
    conn.close()

def save_message(session_id, role, message, confidence=None, matched_question=None):
    conn = connect()
    c = conn.cursor()
    c.execute("INSERT INTO chat_history (session_id, role, message) VALUES (?, ?, ?)", (session_id, role, message))
    conn.commit()
    conn.close()

def get_history(session_id):
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT * FROM chat_history WHERE session_id=? ORDER BY id", (session_id,))
    rows = c.fetchall()
    conn.close()
    return rows

def get_messages():
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT * FROM chat_history ORDER BY id")
    rows = c.fetchall()
    conn.close()
    return rows
