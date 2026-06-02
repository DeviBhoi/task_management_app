import sqlite3

conn = sqlite3.connect("task.db")

cursor = conn.cursor()

# MAKE ALL TASKS ACTIVE

cursor.execute(

    "UPDATE tasks SET active=1"
)

conn.commit()

conn.close()

print("All tasks activated successfully")