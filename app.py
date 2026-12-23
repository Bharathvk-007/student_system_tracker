from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("tasks.db")


# Create database
def create_table():
    con = connect_db()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            priority TEXT,
            due_date TEXT,
            completed INTEGER DEFAULT 0
        )
    """)

    con.commit()
    con.close()


# Display tasks and search
@app.route("/")
def home():
    search = request.args.get("search", "")

    con = connect_db()
    cur = con.cursor()

    cur.execute("""
        SELECT * FROM tasks
        WHERE title LIKE ?
        ORDER BY id DESC
    """, ('%' + search + '%',))

    tasks = cur.fetchall()
    con.close()

    return render_template("index.html", tasks=tasks, search=search)


# Add task
@app.route("/add", methods=["POST"])
def add_task():

    title = request.form["title"]
    priority = request.form["priority"]
    due_date = request.form["due_date"]

    con = connect_db()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO tasks (title, priority, due_date)
        VALUES (?, ?, ?)
    """, (title, priority, due_date))

    con.commit()
    con.close()

    return redirect("/")


# Mark task complete
@app.route("/complete/<int:id>")
def complete_task(id):

    con = connect_db()
    cur = con.cursor()

    cur.execute("""
        UPDATE tasks
        SET completed = 1
        WHERE id = ?
    """, (id,))

    con.commit()
    con.close()

    return redirect("/")


# Delete task
@app.route("/delete/<int:id>")
def delete_task(id):

    con = connect_db()
    cur = con.cursor()

    cur.execute("DELETE FROM tasks WHERE id = ?", (id,))

    con.commit()
    con.close()

    return redirect("/")


if __name__ == "__main__":
    create_table()
    app.run(host="0.0.0.0", port=5000)