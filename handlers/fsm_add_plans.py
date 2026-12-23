from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from handlers import buttons
from database import db



router_fsm_plans = Router()


class AddPlan(StatesGroup):
    title = State()
    description = State()
    type = State()
    category = State()
    horizon = State()
    cause = State()
    link = State()
    notes = State()


@router_fsm_plans.message(Command('add_plan'))
async def start_fsm_plans(message: Message, state: FSMContext):
    await message.answer('Введите название плана:')
    await state.set_state(AddPlan.title)

