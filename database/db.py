import aiosqlite
from database import queries
from datetime import datetime
from zoneinfo import ZoneInfo

path_db = "database/bot.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_tasks)
        await conn.commit()

    print("База данных подключена!")


async def add_task(problem, description, category, deadline, priority, duration, start_time):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_task, (problem, description, category, deadline, priority, duration, start_time))
        await conn.commit()

async def get_task():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_task)
        tasks = await cursor.fetchall()

    return tasks



async def get_today_tasks():
    today = datetime.now(ZoneInfo('Asia/Bishkek')).strftime('%d.%m.%Y')
    async with aiosqlite.connect(path_db) as db:
        async with db.execute(queries.get_today_tasks, (today,)) as cursor:
            return await cursor.fetchall()



async def get_reminder_tasks(today, start_time):
    async with aiosqlite.connect(path_db) as conn:
        async with conn.execute(queries.get_reminder_tasks, (today, start_time)) as cursor:
            return await cursor.fetchall()



async def mark_reminder_sent(task_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.mark_reminder_sent, (task_id,))
        await conn.commit()





async def delete_task(task_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.delete_task, (task_id,))
        await conn.commit()


