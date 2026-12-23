
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from datetime import datetime

from database import db


router_fsm = Router()


class AddProblem(StatesGroup):
    problem = State()
    description = State()
    category = State()
    deadline = State()
    start_time = State()
    priority = State()
    duration = State()
    confirmation = State()




@router_fsm.message(Command('add_problem'))
async def start_fsm(message: Message, state: FSMContext):
    await message.answer("Введите название задачи:")
    await state.set_state(AddProblem.problem)


@router_fsm.callback_query(F.data == 'add_problem')
async def start_fsm_callback(callback: CallbackQuery, state: FSMContext):
    await start_fsm(callback.message, state)
    await callback.answer()




@router_fsm.message(AddProblem.problem)
async def add_problem(message: Message, state: FSMContext):
    await state.update_data(problem=message.text)
    await message.answer("Дайте описание задаче:")
    await state.set_state(AddProblem.description)




@router_fsm.message(AddProblem.description)
async def add_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    await message.answer("Категория задачи:")
    await state.set_state(AddProblem.category)




@router_fsm.message(AddProblem.category)
async def add_category(message: Message, state: FSMContext):
    await state.update_data(category=message.text)
    await message.answer("Дата выполнения (ДД.ММ.ГГГГ):")
    await state.set_state(AddProblem.deadline)





@router_fsm.message(AddProblem.deadline)
async def add_deadline(message: Message, state: FSMContext):
    try:
        datetime.strptime(message.text, '%d.%m.%Y')
    except ValueError:
        await message.answer(
            "Неверный формат даты!\n"
            "Пример: 22.12.2026"
        )
        return
    await state.update_data(deadline=message.text)
    await message.answer(
        "Во сколько начинается задача?\n"
        "Пример: 14:30"
    )
    await state.set_state(AddProblem.start_time)



@router_fsm.message(AddProblem.start_time)
async def add_start_time(message: Message, state: FSMContext):
    try:
        datetime.strptime(message.text, '%H:%M')

    except ValueError:
        await message.answer(
            "Неверный формат времени!\n"
            "Пример: 14:30")
        return
    await state.update_data(start_time=message.text)
    await message.answer("Приоритет задачи:")
    await state.set_state(AddProblem.priority)




@router_fsm.message(AddProblem.priority)
async def add_priority(message: Message, state: FSMContext):
    await state.update_data(priority=message.text)
    await message.answer("Продолжительность задачи:")
    await state.set_state(AddProblem.duration)




@router_fsm.message(AddProblem.duration)
async def add_duration(message: Message, state: FSMContext):
    await state.update_data(duration=message.text)
    data = await state.get_data()
    await message.answer(
        "ПРОВЕРКА ЗАДАЧИ\n\n"
        f"Название — {data['problem']}\n"
        f"Описание — {data['description']}\n"
        f"Категория — {data['category']}\n"
        f"Дата — {data['deadline']}\n"
        f"Время начала — {data['start_time']}\n"
        f"Приоритет — {data['priority']}\n"
        f"Продолжительность — {data['duration']}\n\n"

        "Сохранить задачу?\n"
        "Ответьте: Да или Нет."
    )
    await state.set_state(AddProblem.confirmation)




@router_fsm.message(AddProblem.confirmation)
async def confirm(message: Message, state: FSMContext):
    answer = message.text.strip().lower()

    if answer not in ['да', 'нет']:
        await message.answer(
            "Пожалуйста, ответьте Да или Нет.")
        return

    if answer == 'нет':
        await state.clear()
        await message.answer("Создание задачи отменено.")
        return

    data = await state.get_data()

    await db.add_task(
        problem=data['problem'],
        description=data['description'],
        category=data['category'],
        deadline=data['deadline'],
        priority=data['priority'],
        duration=data['duration'],
        start_time=data['start_time']
    )

    await state.clear()
    await message.answer("Задача успешно сохранена!")
