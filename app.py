"""
Файл: app.py
Задания: 1.1, 1.3, 1.4
"""

from fastapi import FastAPI
from pydantic import BaseModel
from models import User

# ============== СОЗДАЁМ ПРИЛОЖЕНИЕ ==============
app = FastAPI(
    title="FastAPI Контрольная работа",
    description="Решение заданий 1.1, 1.3, 1.4",
    version="1.0.0"
)

# ============== МОДЕЛИ ДЛЯ ЗАДАНИЯ 1.3 ==============
class Numbers(BaseModel):
    num1: float
    num2: float

# ============== ДАННЫЕ ДЛЯ ЗАДАНИЯ 1.4 ==============
my_user = User(
    name="Руслан Турдахунов",
    id=1
)

# ============== ЗАДАНИЕ 1.1 ==============
@app.get("/")
async def root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# ============== ЗАДАНИЕ 1.3 ==============
@app.post("/calculate")
async def calculate(numbers: Numbers):
    result = numbers.num1 + numbers.num2
    return {"result": result}

# ============== ЗАДАНИЕ 1.4 ==============
@app.get("/users")
async def get_user():
    return my_user

# ============== ДОПОЛНИТЕЛЬНЫЕ МАРШРУТЫ ==============
@app.get("/health")
async def health_check():
    return {"status": "ok", "tasks": ["1.1", "1.3", "1.4"]}