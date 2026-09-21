import sqlite3
from pathlib import Path
from django.conf import settings

DATABASE_PATH = Path(settings.DATABASES['default']['NAME'])


def get_db():
    connection = sqlite3.connect(
        str(DATABASE_PATH),
        timeout=15,
        check_same_thread=False,
    )
    connection.row_factory = sqlite3.Row
    connection.execute('PRAGMA busy_timeout = 15000')
    connection.execute('PRAGMA foreign_keys = ON')
    return connection


def init_database():
    db = get_db()
    try:
        db.execute('PRAGMA journal_mode=WAL')
    except sqlite3.OperationalError:
        pass

    db.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            language TEXT DEFAULT 'English',
            level TEXT DEFAULT 'Not Tested',
            lessons_completed INTEGER DEFAULT 0,
            quiz_score REAL DEFAULT 0,
            quiz_attempts INTEGER DEFAULT 0,
            best_quiz_score REAL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    def has_column(table, column):
        return any(r['name'] == column for r in db.execute(f'PRAGMA table_info({table})').fetchall())

    for name, definition in [
        ('language', "TEXT DEFAULT 'English'"),
        ('level', "TEXT DEFAULT 'Not Tested'"),
        ('lessons_completed', 'INTEGER DEFAULT 0'),
        ('quiz_score', 'REAL DEFAULT 0'),
        ('quiz_attempts', 'INTEGER DEFAULT 0'),
        ('best_quiz_score', 'REAL DEFAULT 0'),
    ]:
        if not has_column('users', name):
            db.execute(f'ALTER TABLE users ADD COLUMN {name} {definition}')

    db.execute('''
        CREATE TABLE IF NOT EXISTS lesson_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            lesson_id INTEGER NOT NULL,
            language TEXT NOT NULL,
            completed INTEGER DEFAULT 1,
            completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(user_id, lesson_id, language),
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')

    db.execute('''
        CREATE TABLE IF NOT EXISTS quiz_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            language TEXT NOT NULL,
            score REAL NOT NULL,
            correct INTEGER DEFAULT 0,
            total INTEGER DEFAULT 0,
            previous_score REAL DEFAULT 0,
            improvement REAL DEFAULT 0,
            best_score REAL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')

    # Upgrade databases created by older ORATIO versions.
    for name, definition in [
        ('correct', 'INTEGER DEFAULT 0'),
        ('total', 'INTEGER DEFAULT 0'),
        ('previous_score', 'REAL DEFAULT 0'),
        ('improvement', 'REAL DEFAULT 0'),
        ('best_score', 'REAL DEFAULT 0'),
    ]:
        if not has_column('quiz_attempts', name):
            db.execute(f'ALTER TABLE quiz_attempts ADD COLUMN {name} {definition}')

    db.execute('''
        CREATE TABLE IF NOT EXISTS ai_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            language TEXT NOT NULL,
            user_message TEXT NOT NULL,
            ai_response TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')

    db.execute('''
        CREATE TABLE IF NOT EXISTS voice_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            language TEXT NOT NULL,
            transcript TEXT,
            feedback TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')

    db.execute('UPDATE users SET language = \'English\' WHERE language IS NULL OR language = \'\'')
    db.commit()
    db.close()


def get_completed_lessons(user_id, language):
    db = get_db()
    rows = db.execute('''
        SELECT lesson_id FROM lesson_progress
        WHERE user_id = ? AND language = ? AND completed = 1
        ORDER BY lesson_id
    ''', (user_id, language)).fetchall()
    db.close()
    return {row['lesson_id'] for row in rows}
