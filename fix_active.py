import sqlite3

conn = sqlite3.connect("task.db")

cursor = conn.cursor()

cursor.execute(

    "UPDATE tasks SET active=1 WHERE active IS NULL"
)

conn.commit()

conn.close()

print("Active status fixed successfully")