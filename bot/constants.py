from enum import Enum


class TextAnswers(Enum):
    SUCCESS_REGISTER = "Регистрация прошла успешно"
    ALREADY_REGISTERED = "Вы уже зарегестрированы"
    BAD_INPUT = "Неверный формат ввода данных, попробуйте снова"
    UNAVAILABLE = "В данный момент функция недоступна, попробуйте позже"
    MARK_ADDED = "Оценка успешно добавлена"
    NEED_TO_REGISTER = "Для начала Вам нужно зарегистрироваться: /register"
    ALREADY_HAS_MARK = "Вы уже имеете оценку по данному предмету"
    NO_SCORES = "Вы не добавили ни одной оценки"
