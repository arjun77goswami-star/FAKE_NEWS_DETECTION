import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'database', 'predictions.db')

def get_connection():
    """Returns a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the predictions table if it does not exist."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            prediction TEXT NOT NULL,
            confidence REAL NOT NULL,
            model_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_prediction(text: str, prediction: str, confidence: float, model_name: str) -> int:
    """Saves a prediction record into the SQLite database."""
    init_db()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO predictions (text, prediction, confidence, model_name, created_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (text, prediction, confidence, model_name, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    inserted_id = cursor.lastrowid
    conn.close()
    return inserted_id

def get_history(limit: int = 50) -> list:
    """Retrieves past prediction records ordered by most recent."""
    init_db()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, text, prediction, confidence, model_name, created_at
        FROM predictions
        ORDER BY id DESC
        LIMIT ?
    ''', (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_total_predictions() -> int:
    """Returns the total count of analyzed articles in SQLite."""
    init_db()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM predictions')
    count = cursor.fetchone()[0]
    conn.close()
    return count

if __name__ == '__main__':
    init_db()
    print("Database initialized successfully at:", DB_PATH)
    print("Total Predictions in DB:", get_total_predictions())
