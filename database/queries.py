# ======================================================================================================================================================
# CREATE TABLE
# ======================================================================================================================================================

table_tasks = """
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        problem TEXT NOT NULL,
        description TEXT,
        category TEXT,
        deadline TEXT,
        priority TEXT,
        duration TEXT,
        start_time TEXT,
        reminder_sent INTEGER DEFAULT 0
    )
"""

# ======================================================================================================================================================
# INSERT
# ======================================================================================================================================================

insert_task = """
    INSERT INTO tasks (
        problem,
        description,
        category,
        deadline,
        priority,
        duration,
        start_time
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
"""

# ======================================================================================================================================================
# SELECT
# ======================================================================================================================================================

get_task = """
    SELECT
        id,
        problem,
        description,
        category,
        deadline,
        priority,
        duration,
        start_time
    FROM tasks
"""



get_today_tasks = """
    SELECT
        problem,
        description,
        category,
        deadline,
        priority,
        duration,
        start_time
    FROM tasks
    WHERE deadline = ?
"""



get_reminder_tasks = """
    SELECT
        id,
        problem,
        start_time
    FROM tasks
    WHERE deadline = ?
      AND start_time = ?
      AND reminder_sent = 0
"""


# ======================================================================================================================================================
# UPDATE
# ======================================================================================================================================================

mark_reminder_sent = """
    UPDATE tasks
    SET reminder_sent = 1
    WHERE id = ?
"""


reset_reminder = """
    UPDATE tasks
    SET reminder_sent = 0
    WHERE id = ?
"""

# ======================================================================================================================================================
# DELETE
# ======================================================================================================================================================

delete_task = """
    DELETE FROM tasks 
    WHERE id = ?
"""