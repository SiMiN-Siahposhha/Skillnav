# دیتابیس محلی (SQLite)؛ بدون اینترنت کار می‌کند
import json
import sqlite3
from contextlib import closing
from pathlib import Path

DB_FILE = Path(__file__).parent / "skillnav.db"

def run(sql, args=()):
    with closing(sqlite3.connect(DB_FILE)) as con, con:
        con.execute("CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, name TEXT, birth_date TEXT, avatar TEXT)")
        con.execute("CREATE TABLE IF NOT EXISTS records (kind TEXT PRIMARY KEY, data TEXT)")
        return con.execute(sql, args).fetchall()

def load(kind):
    rows = run("SELECT data FROM records WHERE kind = ?", (kind,))
    return json.loads(rows[0][0]) if rows else {}

def save(kind, data):
    run("INSERT OR REPLACE INTO records VALUES (?, ?)", (kind, json.dumps(data, ensure_ascii=False)))

def get_user(email):
    rows = run("SELECT name, birth_date, avatar FROM users WHERE email = ?", (email,))
    return dict(zip(("name", "birth_date", "avatar"), rows[0])) if rows else None

def save_user(email, name, birth_date, avatar=""):
    run("INSERT OR REPLACE INTO users VALUES (?, ?, ?, ?)", (email, name, birth_date, avatar))
