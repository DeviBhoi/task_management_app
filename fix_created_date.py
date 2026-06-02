import sqlite3

conn = sqlite3.connect("task.db")
cursor = conn.cursor()

cursor.execute("""
UPDATE tasks
SET created_date = due_date
WHERE created_date IS NULL
""")

conn.commit()
conn.close()

print("Updated Successfully")