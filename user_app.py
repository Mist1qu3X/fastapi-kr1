"""
Файл: user_app.py
Отдельное приложение для задания 1.4
Запуск: uvicorn user_app:app --reload --port 8002
"""

from fastapi import FastAPI
from models import User

app = FastAPI(title="User App", description="Задание 1.4: Pydantic модель User")

my_user = User(
    name="Руслан Турдахунов",
    id=1
)

@app.get("/")
def root():
    return {
        "message": "User App работает!",
        "instruction": "Перейди на /users для выполнения задания 1.4"
    }

@app.get("/users")
def get_user():
    return my_user