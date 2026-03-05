import sqlite3
from datetime import datetime


def init_db():
    conn = sqlite3.connect("fraud.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            probability REAL,
            risk TEXT,
            date TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_transaction(amount, probability, risk):
    conn = sqlite3.connect("fraud.db")
    c = conn.cursor()

    c.execute("""
        INSERT INTO transactions (amount, probability, risk, date)
        VALUES (?, ?, ?, ?)
    """, (amount, probability, risk,
          datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    conn.commit()
    conn.close()


def get_transactions():
    conn = sqlite3.connect("fraud.db")
    c = conn.cursor()

    c.execute("SELECT * FROM transactions ORDER BY id DESC")
    data = c.fetchall()

    conn.close()
    return data