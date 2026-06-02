from flask import Flask, render_template, request, redirect
import sqlite3
import os
from datetime import datetime, timedelta

app = Flask(__name__)

# =========================
# DASHBOARD
# =========================
@app.route("/")
def landing():
    return render_template("home.html")

@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("task.db")

    
    print("TASK MANAGER DB =", os.path.abspath("task.db"))

    cursor = conn.cursor()

    today = datetime.today().date()
    

    # CHECK OVERDUE TASKS

    cursor.execute("SELECT * FROM tasks")

    all_tasks = cursor.fetchall()

    for task in all_tasks:

        task_id = task[0]

        due_date = task[3]

        status = task[5]

        try:
            due_date_obj = datetime.strptime(
                due_date,
                "%Y-%m-%d"
            ).date()

        except:
            continue

        # AUTO OVERDUE UPDATE

        if status != "Completed" and due_date_obj < today:

            cursor.execute(
                "UPDATE tasks SET status=? WHERE id=?",
                ("Overdue", task_id)
            )

    conn.commit()

    

    # TASK COUNT

    cursor.execute(
        "SELECT COUNT(*) FROM tasks"
    )

    task_count = cursor.fetchone()[0]

    # CHATBOT QUERY COUNT

    shared_conn = sqlite3.connect(
    r"C:\Users\sunit\Downloads\Final Hindalco project\chatbot_ai_project (2)\shared_data.db"
)

    shared_cursor = shared_conn.cursor()

    shared_cursor.execute(
        "SELECT COUNT(*) FROM queries"
    )

    chatbot_count = shared_cursor.fetchone()[0]
    shared_conn.close()
    print("TASK COUNT =", task_count)
    print("CHATBOT COUNT =", chatbot_count)
    print("TOTAL COUNT =", task_count + chatbot_count)

     

    # TOTAL TASKS

    total_tasks = task_count 

    # PENDING TASKS

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Pending'"
    )

    pending_tasks = cursor.fetchone()[0]

    # COMPLETED TASKS

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
    )

    completed_tasks = cursor.fetchone()[0]

    # OVERDUE TASKS

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Overdue'"
    )

    overdue_tasks = cursor.fetchone()[0]

    print("TOTAL =", total_tasks)
    print("PENDING =", pending_tasks)
    print("COMPLETED =", completed_tasks)
    print("OVERDUE =", overdue_tasks)

    # =========================
    # ALERT SYSTEM
    # =========================

    alerts = []

    # OVERDUE ALERT

    if overdue_tasks > 0:

        alerts.append(

            f"🔴 {overdue_tasks} overdue task(s) found!"
        )

    # HIGH PRIORITY ALERT

    cursor.execute(

        "SELECT COUNT(*) FROM tasks WHERE priority='High' AND status='Pending'"
    )

    high_priority_tasks = cursor.fetchone()[0]

    if high_priority_tasks > 0:

        alerts.append(

            f"⚠ {high_priority_tasks} high priority pending task(s)!"
        )

    # TOO MANY PENDING TASKS

    if pending_tasks >= 5:

        alerts.append(

            "⚠ Too many pending tasks!"
        )

    conn.close()

    

    return render_template(

        "dashboard.html",

        total_tasks=total_tasks,

        pending_tasks=pending_tasks,

        completed_tasks=completed_tasks,

        overdue_tasks=overdue_tasks,

        alerts=alerts
    )

# =========================
# CREATE TASK
# =========================

@app.route("/create-task", methods=["GET", "POST"])
def create_task():

    if request.method == "POST":

        title = request.form["title"]

        description = request.form["description"]

        assigned_to = request.form["assigned_to"]

        priority = request.form["priority"]

        status = "Pending"

        # TODAY DATE

        today = datetime.today()
        created_date = today.strftime("%Y-%m-%d")

        # SMART PRIORITY DEADLINE

        if priority == "High":

            due_date = today + timedelta(days=3)

        elif priority == "Medium":

            due_date = today + timedelta(days=7)

        else:

            due_date = today + timedelta(days=10)

        due_date = due_date.strftime("%Y-%m-%d")

        conn = sqlite3.connect("task.db")

        cursor = conn.cursor()

        cursor.execute("""

        INSERT INTO tasks
        (
            title,
            description,
            due_date,
            priority,
            status,
            assigned_to,
            active,
            created_date
        )

        VALUES (?, ?, ?, ?, ?, ?, ?,?)

        """, (

            title,
            description,
            due_date,
            priority,
            status,
            assigned_to,
            1,
            created_date
        ))

        conn.commit()

        conn.close()

        return redirect("/tasks")

    return render_template("create_task.html")


# =========================
# VIEW TASKS + SEARCH + FILTER
# =========================

@app.route("/tasks")
def tasks():

    search_query = request.args.get("search", "")

    status_filter = request.args.get("status_filter", "")

    priority_filter = request.args.get("priority_filter", "")

    conn = sqlite3.connect("task.db")

     

    print("TASK MANAGER DB:")
    print(os.path.abspath("task.db"))

    cursor = conn.cursor()

    query = "SELECT * FROM tasks WHERE 1=1 ORDER BY id DESC"

    values = []

    # SEARCH

    if search_query:

        query += " AND title LIKE ?"

        values.append('%' + search_query + '%')

    # STATUS FILTER

    if status_filter:

        query += " AND status=?"

        values.append(status_filter)

    # PRIORITY FILTER

    if priority_filter:

        query += " AND priority=?"

        values.append(priority_filter)

    cursor.execute(query, values)

    tasks = cursor.fetchall()

    print("RAW TASKS FROM DB:")
    for t in tasks[-5:]:
        print(t)

    updated_tasks = []

    today = datetime.today().date()

    for task in tasks:

        task_id = task[0]

        title = task[1]

        description = task[2]

        due_date = task[3]

        priority = task[4]

        status = task[5]

        assigned_to = task[6]

        active = task[7]

        if len(task) > 8:
            created_date = task[8]
        else:
            created_date = ""

        try:
           due_date_obj = datetime.strptime(
               due_date,
               "%Y-%m-%d"
           ).date()
        except:
           due_date_obj = today

        # AUTO OVERDUE CHECK

        if status != "Completed" and due_date_obj < today:

            status = "Overdue"

            cursor.execute(

                "UPDATE tasks SET status=? WHERE id=?",

                ("Overdue", task_id)
            )

            conn.commit()

        updated_tasks.append(

            (
                task_id,
                title,
                description,
                due_date,
                priority,
                status,
                assigned_to,
                active,
                created_date
            )
        )
       

    print("TOTAL TASKS FOUND =", len(updated_tasks))
    print(updated_tasks[-5:])

    return render_template(

        "tasks.html",

         tasks=updated_tasks,

         

         search_query=search_query
    )

        

# =========================
# EDIT TASK
# =========================

@app.route("/edit-task/<int:id>", methods=["GET", "POST"])
def edit_task(id):

    conn = sqlite3.connect("task.db")

    cursor = conn.cursor()

    cursor.execute(

        "SELECT * FROM tasks WHERE id=?",

        (id,)
    )

    task = cursor.fetchone()

    # FREEZE COMPLETED TASK

    if task[5] == "Completed":

        conn.close()

        return redirect("/tasks")

    # UPDATE TASK

    if request.method == "POST":

        title = request.form["title"]

        description = request.form["description"]

        assigned_to = request.form["assigned_to"]

        priority = request.form["priority"]

        status = request.form["status"]

        today = datetime.today()

        # SMART DATE UPDATE

        if priority == "High":

            due_date = today + timedelta(days=3)

        elif priority == "Medium":

            due_date = today + timedelta(days=7)

        else:

            due_date = today + timedelta(days=10)

        due_date = due_date.strftime("%Y-%m-%d")

        cursor.execute("""

        UPDATE tasks

        SET

        title=?,
        description=?,
        due_date=?,
        priority=?,
        status=?,
        assigned_to=?

        WHERE id=?

        """, (

            title,
            description,
            due_date,
            priority,
            status,
            assigned_to,
            id
        ))

        conn.commit()

        conn.close()

        return redirect("/tasks")

    conn.close()

    return render_template(

        "edit_task.html",

        task=task
    )

# =========================
# ACTIVATE / DEACTIVATE TASK
# =========================

@app.route("/toggle-task/<int:id>")
def toggle_task(id):

    conn = sqlite3.connect("task.db")

    cursor = conn.cursor()

    # GET CURRENT ACTIVE STATUS

    cursor.execute(

        "SELECT active FROM tasks WHERE id=?",

        (id,)
    )

    task = cursor.fetchone()

    if not task:

        conn.close()

        return redirect("/tasks")

    current_status = task[0]

    # TOGGLE STATUS

    if current_status == 1:

        new_status = 0

    else:

        new_status = 1

    # UPDATE DATABASE

    cursor.execute(

        "UPDATE tasks SET active=? WHERE id=?",

        (new_status, id)
    )

    conn.commit()

    conn.close()

    return redirect("/tasks")
# =========================
# AI CHATBOT
# =========================

@app.route("/chatbot-page", methods=["GET", "POST"])
def chatbot_page():

    if request.method == "POST":

        message = request.form["message"]

        # DEFAULT VALUES

        title = "System Issue"

        assigned_to = "IT Team"

        status = "Pending"

        # PRIORITY DETECTION

        if "server" in message.lower():

            priority = "High"

            due_days = 3

        elif "internet" in message.lower():

            priority = "Medium"

            due_days = 7

        else:

            priority = "Low"

            due_days = 10

        # AUTO DEADLINE
        created_date = datetime.today().strftime("%Y-%m-%d")
        due_date = (
            datetime.today() +
            timedelta(days=due_days)
        ).strftime("%Y-%m-%d")

        # DATABASE INSERT

        conn = sqlite3.connect("task.db")

        cursor = conn.cursor()

        cursor.execute("""

        INSERT INTO tasks
        (
            title,
            description,
            due_date,
            priority,
            status,
            assigned_to,
            active,
            created_date
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?)

        """, (

            title,
            message,
            due_date,
            priority,
            status,
            assigned_to,
            1,
            created_date
        ))

        conn.commit()

        conn.close()

        return redirect("/tasks")

    return render_template("chatbot.html")

    
# =========================
# RUN APP
# =========================

if __name__ == "__main__":

    app.run(debug=True)