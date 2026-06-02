import sqlite3

conn = sqlite3.connect(
    r"C:\Users\sunit\Downloads\Final Hindalco project\chatbot_ai_project (2)\shared_data.db"
)

cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS queries")

cursor.execute("""

CREATE TABLE queries (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    query TEXT

)

""")

conn.commit()

conn.close()

print("Database Updated Successfully")