from fastapi import FastAPI
from pydantic import BaseModel

my_awesome_app = FastAPI()

@my_awesome_app.get("/")
async def root():
    return {"message": "Автоперезагрузка действительно работает"}


class Numbers(BaseModel):
    num1: float
    num2: float

calc_app = FastAPI()

@calc_app.post("/calculate")
async def calculate(numbers: Numbers):
    result = numbers.num1 + numbers.num2
    return {"result": result}