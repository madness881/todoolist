import sqlite3
from db import queries
from config import db_path
from datetime import datetime

def init_db():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_TABLE_task)
    print("База данных подключена!")
    conn.commit()
    conn.close()

def get_tasks(filter_type='all'):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    if filter_type == 'completed':
        cursor.execute(queries.SELECT_TASKS_completed)
    elif filter_type == 'uncompleted':
        cursor.execute(queries.SELECT_TASKS_uncompleted)
    elif filter_type == 'in_progress':
        cursor.execute(queries.SELECT_TASKS_in_progress)
    else:
        cursor.execute(queries.SELECT_TASKS)

    tasks = cursor.fetchall()
    conn.close()
    return tasks

def add_task(task):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    cursor.execute(queries.INSERT_TASK, (task, created_at))
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return task_id

def update_task(task_id, new_task=None, completed=None, in_progress=None):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    if new_task is not None:
        cursor.execute(queries.UPDATE_TASK, (new_task, task_id))

    if completed is not None:
        cursor.execute("UPDATE tasks SET completed = ? WHERE id = ?", (completed, task_id))

    if in_progress is not None:
        cursor.execute("UPDATE tasks SET in_progress = ? WHERE id = ?", (in_progress, task_id))

    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_TASK, (task_id,))
    conn.commit()
    conn.close()

def delete_completed_tasks():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_TASKS_completed)
    conn.commit()
    conn.close()
