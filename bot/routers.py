from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot.constants import TextAnswers
from bot.service import Service

router = Router()


class RegisterState(StatesGroup):
    waiting_for_register_data = State()


class ScoreState(StatesGroup):
    waiting_for_score = State()


@router.message(Command("start"))
async def start_cmd_handler(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(("Добро пожаловать! Для начала Вам нужно зарегестрироваться\nВведите /register"))


@router.message(Command("register"))
async def register_cmd__handler(message: types.Message, state: FSMContext) -> None:
    await state.set_state(RegisterState.waiting_for_register_data)
    await message.answer("Введите имя и фамилию через пробел")


@router.message(RegisterState.waiting_for_register_data)
async def register_state_handler(message: types.Message, state: FSMContext, service: Service) -> None:
    data = message.text.split(" ")
    if len(data) != 2 or not data[0].isalpha() or not data[1].isalpha():
        await message.answer(TextAnswers.BAD_INPUT.value)
        return
    ans = await service.register(message.from_user.id, data[0], data[1])
    await message.answer(ans)
    await state.clear()


@router.message(Command("enter_score"))
async def enter_score_cmd_handler(message: types.Message, service: Service) -> None:
    subjects = await service.get_subjects()
    if not subjects:
        await message.answer(TextAnswers.UNAVAILABLE.value)
        return
    builder = InlineKeyboardBuilder()
    for subject in subjects:
        builder.button(text=subject, callback_data=f"sub:{subject}")
    builder.adjust(2)
    await message.answer("Выберите предмет:", reply_markup=builder.as_markup())


@router.callback_query(F.data.startswith("sub:"))
async def enter_score_callback_handler(callback: types.CallbackQuery, state: FSMContext) -> None:
    subject = callback.data.split(":")[1]
    await state.set_state(ScoreState.waiting_for_score)
    await state.update_data(subject=subject)
    await callback.message.answer(f"Введите Вашу оценку по предмету {subject} от 0 до 100")
    await callback.answer()


@router.message(ScoreState.waiting_for_score)
async def enter_score_state_handler(message: types.Message, state: FSMContext, service: Service) -> None:
    data = await state.get_data()

    try:
        score = int(message.text)
    except ValueError:
        await message.answer(TextAnswers.BAD_INPUT.value)
        return

    ans = await service.enter_score(int(message.from_user.id), data["subject"], score)
    await message.answer(ans)
    await state.clear()


@router.message(Command("view_scores"))
async def view_scores_cmd_handler(message: types.Message, service: Service) -> None:
    ans = await service.get_scores(int(message.from_user.id))
    await message.answer(ans)
