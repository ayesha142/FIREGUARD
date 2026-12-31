
import sqlite3
import json
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "fireguard.db"


def init_db():
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS monitoring_rounds (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                readings TEXT NOT NULL
            )
        """)
        connection.commit()


def save_round(readings):
    with sqlite3.connect(DB_PATH) as connection:
        cursor = connection.execute(
            "INSERT INTO monitoring_rounds (readings) VALUES (?)",
            (json.dumps(readings),)
        )
        connection.commit()
        return cursor.lastrowid


def get_latest_round():
    with sqlite3.connect(DB_PATH) as connection:
        row = connection.execute("""
            SELECT id, created_at, readings
            FROM monitoring_rounds
            ORDER BY id DESC
            LIMIT 1
        """).fetchone()

    if row is None:
        return None

    return {
        "round_number": row[0],
        "created_at": row[1],
        "data": json.loads(row[2])
    }


def get_previous_round():
    with sqlite3.connect(DB_PATH) as connection:
        row = connection.execute("""
            SELECT id, created_at, readings
            FROM monitoring_rounds
            ORDER BY id DESC
            LIMIT 1 OFFSET 1
        """).fetchone()

    if row is None:
        return None

    return {
        "round_number": row[0],
        "created_at": row[1],
        "data": json.loads(row[2])
    }


def get_all_rounds():
    with sqlite3.connect(DB_PATH) as connection:
        rows = connection.execute("""
            SELECT id, created_at
            FROM monitoring_rounds
            ORDER BY id DESC
        """).fetchall()

    return [
        {
            "round_number": row[0],
            "created_at": row[1]
        }
        for row in rows
    ]
