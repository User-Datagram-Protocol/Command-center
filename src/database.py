import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "command_center.db"


def initialize_database():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT NOT NULL DEFAULT 'Medium',
            completed INTEGER NOT NULL DEFAULT 0,
            due_date TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def add_task(title, description=None, priority="Medium", due_date=None):
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        INSERT INTO tasks (title, description, priority, due_date)
        VALUES (?, ?, ?, ?)
    """, (title, description, priority, due_date))

    connection.commit()
    connection.close()


def get_tasks():
	connection = sqlite3.connect(DB_PATH)
	cursor = connection.execute("SELECT * FROM tasks")
	tasks = cursor.fetchall()

	connection.close()
	return tasks
