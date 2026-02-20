"""
Файл: models.py
Все Pydantic модели для всех заданий
"""

from pydantic import BaseModel, field_validator
import re

# ============== ЗАДАНИЕ 1.4 ==============
class User(BaseModel):
    name: str
    id: int

# ============== ЗАДАНИЕ 1.5 ==============
class UserWithAge(BaseModel):
    name: str
    age: int

# ============== ЗАДАНИЯ 2.1 и 2.2 ==============
class Feedback(BaseModel):
    name: str
    message: str

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str) -> str:
        if len(v) < 2:
            raise ValueError('Имя должно содержать минимум 2 символа')
        if len(v) > 50:
            raise ValueError('Имя должно содержать максимум 50 символов')
        return v

    @field_validator('message')
    @classmethod
    def validate_message(cls, v: str) -> str:
        if len(v) < 10:
            raise ValueError('Сообщение должно содержать минимум 10 символов')
        if len(v) > 500:
            raise ValueError('Сообщение должно содержать максимум 500 символов')

        forbidden_words = ['крингк', 'рофл', 'вайб']
        message_lower = v.lower()
        
        for word in forbidden_words:
            if word in message_lower:
                raise ValueError('Использование недопустимых слов')
        
        return v