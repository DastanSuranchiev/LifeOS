from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from html import escape

from database import db


TIMEZONE = ZoneInfo("Asia/Bishkek")


# Уведомление с планом на сегодня
async def send_daily_plan(bot, chat_id):
    tasks = await db.get_today_tasks()

    if not tasks:
        text = "Доброе утро!\n\nНа сегодня запланированных задач нет."
    else:
        text = "ДОБРОЕ УТРО!\n\nПЛАНЫ НА СЕГОДНЯ:\n\n"

        for number, task in enumerate(tasks, start=1):
            problem, description, category, deadline, priority, duration, start_time = task

            text += (
                f"{number}. {escape(problem)}\n"
                f"Начало: {escape(start_time or 'Не указано')}\n"
                f"Приоритет: {escape(priority or 'Не указан')}\n\n"
            )

    await bot.send_message(chat_id, text)


# Напоминание за 15 минут
async def check_reminders(bot, chat_id):
    now = datetime.now(TIMEZONE)
    reminder_time = now + timedelta(minutes=15)

    today = reminder_time.strftime("%d.%m.%Y")
    start_time = reminder_time.strftime("%H:%M")

    tasks = await db.get_reminder_tasks(today, start_time)

    for task_id, problem, task_start_time in tasks:
        await bot.send_message(
            chat_id,
            f"НАПОМИНАНИЕ!\n\n"
            f"Через 15 минут начнётся задача:\n"
            f"{problem}\n\n"
            f"Начало: {task_start_time}"
        )

        await db.mark_reminder_sent(task_id)


# Напоминание составить план на завтра
async def remind_plan_tomorrow(bot, chat_id):
    await bot.send_message(
        chat_id,
        "ВРЕМЯ ПЛАНИРОВАТЬ!\n\n"
        "Составь план на завтра и подготовь задачи к следующему дню."
    )


# Запуск планировщика
def start_scheduler(bot, chat_id):
    scheduler = AsyncIOScheduler(timezone=TIMEZONE)

    scheduler.add_job(
        send_daily_plan,
        trigger="cron",
        hour=8,
        minute=0,
        args=[bot, chat_id]
    )

    scheduler.add_job(
        check_reminders,
        trigger="interval",
        minutes=1,
        args=[bot, chat_id]
    )

    scheduler.add_job(
        remind_plan_tomorrow,
        trigger="cron",
        hour=21,
        minute=0,
        args=[bot, chat_id]
    )

    scheduler.start()

    return scheduler