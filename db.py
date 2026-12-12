import sqlite3

DB = "expenses.db"

def connect():
    return sqlite3.connect(DB)

def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL,      -- YYYY-MM-DD
                note TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                category TEXT PRIMARY KEY,
                monthly_limit REAL NOT NULL
            )
        """)

def add_expense(amount, category, date, note=""):
    with connect() as conn:
        conn.execute(
            "INSERT INTO expenses (amount, category, date, note) VALUES (?, ?, ?, ?)",
            (amount, category, date, note),
        )

def edit_expense(exp_id, amount, category, date, note):
    with connect() as conn:
        conn.execute(
            "UPDATE expenses SET amount=?, category=?, date=?, note=? WHERE id=?",
            (amount, category, date, note, exp_id),
        )

def delete_expense(exp_id):
    with connect() as conn:
        conn.execute("DELETE FROM expenses WHERE id=?", (exp_id,))

def search(category=None, start=None, end=None):
    query = "SELECT * FROM expenses WHERE 1=1"
    params = []
    if category:
        query += " AND category = ?"; params.append(category)
    if start:
        query += " AND date >= ?"; params.append(start)
    if end:
        query += " AND date <= ?"; params.append(end)
    query += " ORDER BY date DESC"
    with connect() as conn:
        return conn.execute(query, params).fetchall()