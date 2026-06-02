import sqlite3

conn = sqlite3.connect("task.db")
cursor = conn.cursor()

try:
    cursor.execute(
        "ALTER TABLE tasks ADD COLUMN active INTEGER DEFAULT 1"
    )
    print("active column added")
except:
    print("active column already exists")

try:
    cursor.execute(
        "ALTER TABLE tasks ADD COLUMN created_date TEXT"
    )
    print("created_date column added")
except:
    print("created_date column already exists")

conn.commit()
conn.close()

print("Database Updated Successfully")