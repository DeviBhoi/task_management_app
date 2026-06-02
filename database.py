import sqlite3

conn = sqlite3.connect("task.db")

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS tasks(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT,

    description TEXT,

    due_date TEXT,

    priority TEXT,

    status TEXT,

    assigned_to TEXT

)

""")

conn.commit()

conn.close()

print("Database Created Successfully")