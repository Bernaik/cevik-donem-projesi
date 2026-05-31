import sqlite3

def init_db():

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS stories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        topic TEXT,
        story TEXT
    )
    """)

    conn.commit()

    conn.close()