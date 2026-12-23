from aiogram import  Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from handlers import buttons
from database import db
from tabulate import tabulate
from datetime import datetime





router_commands = Router()

@router_commands.message(Command('start'))
async def start(message: Message):
    await message.answer(
                        '╔══════════════════════════════╗\n'
                        '                               LIFE OS\n'
                        '            Personal Management System\n'
                        '╚══════════════════════════════╝\n',
                        reply_markup=buttons.menu_inline)












@router_commands.message(Command("my_tasks"))
async def my_tasks(message: Message):
    await message.answer(   '📅📅📅📅📅📅📅📅📅📅📅📅📅📅📅📅📅\n'
                            '╔══════════════════════════════╗\n'
                            '                              ЗАДАНИЯ\n'
                            '╚══════════════════════════════╝\n'
                            '📅📅📅📅📅📅📅📅📅📅📅📅📅📅📅📅📅\n',
                            reply_markup=buttons.my_plans_inline)
@router_commands.callback_query(F.data == 'my_tasks')
async def my_tasks_callback(callback: CallbackQuery):
    await my_tasks(callback.message)
    await callback.answer()











@router_commands.message(Command('tasks'))
async def get_task(message: Message):
    tasks = await db.get_task()

    if not tasks:
        await message.answer('У вас пока нет запланированных задач.')
        return

    for id, problem, description, category, deadline, priority, duration, start_time in tasks:

        await message.answer(
            f'<b>{problem.upper()}</b>\n\n'
            f'<b>Описание:</b> {description}\n'
            f'<b>Категория:</b> {category}\n'
            f'<b>Дедлайн:</b> {deadline}\n'
            f'<b>Приоритет:</b> {priority}\n'
            f'<b>Продолжительность:</b> {duration}\n'
            f'<b>Начало задания:</b> {start_time}',

            parse_mode='HTML',
            reply_markup=buttons.task_action(id=id ),

)
        


@router_commands.callback_query(F.data == 'tasks')
async def tasks_callback(callback: CallbackQuery):
    await get_task(callback.message)
    await callback.answer()












@router_commands.message(Command('my_day'))
async def my_day(message: Message):
    months = [
    "Янв", "Фев", "Март", "Апр",
    "Май", "Июнь", "Июль", "Авг",
    "Сен", "Окт", "Нояб", "Дек"
    ]   
    now = datetime.now()
    t = f"{now.day} {months[now.month - 1]}"
    await message.answer(   '🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅\n'
                            '╔══════════════════════════════╗\n'
                            '                             МОЙ ДЕНЬ\n'
                            '╚══════════════════════════════╝\n'
                            '🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅🌅\n')
    await message.answer(f'Сегодня: {t}')
    await message.answer("ЗАДАНИЯ НА СЕГОДНЯ:")
    await get_today_task(message)
async def get_today_task(message: Message):
    tasks = await db.get_today_tasks()
    now = datetime.now().strftime("%d.%m.%Y")
    today_tasks = []
    for problem, description, category, deadline, priority, duration, start_time in tasks:
        if deadline == now:
            today_tasks.append(
                (problem, description, category, deadline, priority, duration, start_time))
    if not today_tasks:
        await message.answer('На сегодня задач нет.')
        return
    for problem, description, category, deadline, priority, duration, start_time in today_tasks:
    
        await message.answer(
            text=(
                f'<b>{problem.upper()}</b>\n\n'
                f'<b>Описание:</b> {description}\n'
                f'<b>Категория:</b> {category}\n'
                f'<b>Дедлайн:</b> {deadline}\n'
                f'<b>Приоритет:</b> {priority}\n'
                f'<b>Продолжительность:</b> {duration}\n'
                f'<b>Начало задания:</b> {start_time}'
            ),
            parse_mode='HTML'
        )

@router_commands.callback_query(F.data == 'my_day')
async def my_day_callback(callback: CallbackQuery):
    await my_day(callback.message)
    await callback.answer()










@router_commands.message(Command('my_plans'))
async def my_plans(message: Message):
    await message.answer(   
        '📋📋📋📋📋📋📋📋📋📋📋📋📋📋📋📋📋\n'
        '╔══════════════════════════════╗\n'
        '                             ПЛАНЫ\n'
        '╚══════════════════════════════╝\n'
        '📋📋📋📋📋📋📋📋📋📋📋📋📋📋📋📋📋\n')
@router_commands.callback_query(F.data == 'my_plans')
async def my_plans_callback(callback: CallbackQuery):
    await my_plans(callback.message)
    await callback.answer()




@router_commands.callback_query(F.data.startswith('delete:'))
async def delete_task_callback(callback: CallbackQuery):
    id = int(callback.data.split(':')[1])

    await callback.message.edit_reply_markup(
        reply_markup=buttons.confirm_delete(id)
    )

    await callback.message.answer(
        'Вы действительно хотите удалить задание?'
    )

    await callback.answer()


@router_commands.callback_query(F.data.startswith('confirm_delete:'))
async def confirm_delete_task(callback: CallbackQuery):
    id = int(callback.data.split(':')[1])

    await db.delete_task(id)

    await callback.message.delete()

    await callback.answer('Задание удалено!')


@router_commands.callback_query(F.data.startswith('cancel_delete:'))
async def cancel_delete_task(callback: CallbackQuery):
    id = int(callback.data.split(':')[1])

    await callback.message.edit_reply_markup(
        reply_markup=None
    )

    await callback.message.answer('Удаление отменено!')

    await callback.answer() 