"""
Довольно неудобно использовать встроенный валидатор NumberRange для ограничения числа по его длине.
Создадим свой для поля phone. Создайте валидатор обоими способами.
Валидатор должен принимать на вход параметры min и max — минимальная и максимальная длина,
а также опциональный параметр message (см. рекомендации к предыдущему заданию).
"""
from typing import Optional

from flask_wtf import FlaskForm
from wtforms import Field
from wtforms.validators import ValidationError

def number_length(min: int, max: int, message: Optional[str] = None):
    def _number_length(form, field):
        data = str(field.data)
        if len(data) < min or len(data) > max:
            raise ValidationError(message or f'The length should be {max} characters.')
    return _number_length



class NumberLength:
    def __init__(self, min: int, max: int, message: Optional[str] = None):
        self.min = min
        self.max = max
        self.message = message

    def __call__(self, form, field):
        data = str(field.data)
        length = len(data)
        if length < self.min or length > self.max:
            message = self.message or f'The length should be {self.max} characters.'
            raise ValidationError(message)
