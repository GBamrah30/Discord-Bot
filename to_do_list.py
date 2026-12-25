from config import database
import sqlite3
import pathlib
from datetime import datetime as dt

# Build the db path once; every function below uses it
db_folder = pathlib.Path(database)
db_folder.mkdir(parents=True, exist_ok=True)
DB_PATH = db_folder / "test_list.db"

NEW = "New"
DONE = "Done"


def create_table():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS to_do_list(
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Task TEXT,
            Date_Entered TEXT,
            Status TEXT,
            Date_Completed TEXT
        )
    """)

    con.commit()
    con.close()


def add_task(task):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    current_time = dt.now().strftime("%m/%d/%Y")

    cur.execute(
        "INSERT INTO to_do_list(Task, Date_Entered, Status) VALUES (?, ?, ?)",
        (task, current_time, NEW),
    )
    new_id = cur.lastrowid

    con.commit()
    con.close()
    return new_id


def view_tasks():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    rows = cur.execute("SELECT ID, Task, Status FROM to_do_list ORDER BY ID").fetchall()

    con.close()
    return rows


def complete_task(task_id):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    row = cur.execute("SELECT Status FROM to_do_list WHERE ID = ?", (task_id,)).fetchone()

    if row is None:
        con.close()
        return "missing"

    if row[0] == DONE:
        con.close()
        return "already_done"

    current_time = dt.now().strftime("%m/%d/%Y")
    cur.execute(
        "UPDATE to_do_list SET Status = ?, Date_Completed = ? WHERE ID = ?",
        (DONE, current_time, task_id),
    )

    con.commit()
    con.close()
    return "done"


def remove_task(task_id):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute("DELETE FROM to_do_list WHERE ID = ?", (task_id,))
    deleted = cur.rowcount > 0

    con.commit()
    con.close()
    return deleted
