CREATE_TABLE_task = """
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        task TEXT NOT NULL,
        completed INTEGER DEFAULT 0,
        in_progress INTEGER DEFAULT 0,
        created_at TEXT NOT NULL
    )
"""

INSERT_TASK = """
    INSERT INTO tasks (task, created_at) VALUES (?, ?)
"""

SELECT_TASKS = """
    SELECT id, task, completed, in_progress, created_at FROM tasks
"""

SELECT_TASKS_completed = """
    SELECT id, task, completed, in_progress, created_at FROM tasks WHERE completed = 1
"""

SELECT_TASKS_uncompleted = """
    SELECT id, task, completed, in_progress, created_at FROM tasks WHERE completed = 0
"""

SELECT_TASKS_in_progress = """
    SELECT id, task, completed, in_progress, created_at FROM tasks WHERE in_progress = 1
"""

UPDATE_TASK = "UPDATE tasks SET task = ? WHERE id = ?"

DELETE_TASK = "DELETE FROM tasks WHERE id = ?"

DELETE_TASKS_completed = "DELETE FROM tasks WHERE completed = 1"
