"""
Файл: simple_calc.py
Простой калькулятор для тестирования POST-запросов
Запуск: uvicorn simple_calc:app --reload --port 8001
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Numbers(BaseModel):
    num1: float
    num2: float

@app.get("/")
def root():
    return {"message": "Калькулятор работает! Используй POST /calculate"}

@app.post("/calculate")
def calculate(numbers: Numbers):
    result = numbers.num1 + numbers.num2
    return {"result": result}

@app.get("/health")
def health():
    return {"status": "alive", "port": 8001}