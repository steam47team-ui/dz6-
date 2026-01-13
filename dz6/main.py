import sqlite3


conn = sqlite3.connect("homework.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT NOT NULL,
    is_active INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    user_id INTEGER NOT NULL,
    is_done INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

conn.commit()
print("Tables created")

users = [
    ("Ислам", "islam.arnas@gmail.com", 1),
    ("Арнас", "arnas.khan@gmail.com", 1),
    ("Дильор", "dilor.dev@gmail.com", 0),
]

cursor.executemany(
    "INSERT INTO users (username, email, is_active) VALUES (?, ?, ?)",
    users
)
conn.commit()


cursor.execute(
    "SELECT id, username, email, is_active FROM users"
)

cursor.execute(
    "SELECT id, username, email FROM users WHERE is_active = 1"
)

cursor.execute(
    "SELECT id, username, email FROM users WHERE id = ?",
    (1,)
)


tasks = [
    ("Изучить Python", 1, 0),
    ("Сделать ДЗ", 1, 1),
    ("Прочитать документацию", 2, 0),
    ("Написать проект", 2, 0),
    ("Повторить SQL", 3, 1),
]

cursor.executemany(
    "INSERT INTO tasks (title, user_id, is_done) VALUES (?, ?, ?)",
    tasks
)
conn.commit()


cursor.execute(
    "SELECT id, title, user_id, is_done FROM tasks"
)

cursor.execute(
    "SELECT id, title, is_done FROM tasks WHERE user_id = ?",
    (2,)
)

cursor.execute(
    "SELECT id, title, user_id FROM tasks WHERE is_done = 0"
)


cursor.execute(
    "UPDATE users SET email = ? WHERE id = ?",
    ("islam.new@gmail.com", 1)
)

cursor.execute(
    "UPDATE tasks SET is_done = 1 WHERE id = ?",
    (3,)
)

cursor.execute(
    "UPDATE users SET is_active = 0 WHERE id = ?",
    (2,)
)

conn.commit()

cursor.execute(
    "DELETE FROM tasks WHERE id = ?",
    (5,)
)

cursor.execute(
    "DELETE FROM users WHERE id = ?",
    (3,)
)

conn.commit()


conn.close()
