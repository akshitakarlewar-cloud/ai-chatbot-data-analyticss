
import sqlite3

DB_NAME = "data/chatbot.db"


def connect():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT,
            role TEXT,
            message TEXT,
            confidence REAL,
            matched_question TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_message(session_id, role, message, confidence=None, matched_question=None):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO messages
        (session_id, role, message, confidence, matched_question)
        VALUES (?, ?, ?, ?, ?)
    """, (session_id, role, message, confidence, matched_question))

    conn.commit()
    conn.close()


def get_messages():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM messages ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows
