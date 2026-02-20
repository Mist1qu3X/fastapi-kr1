# test.py - ОДИН ФАЙЛ ДЛЯ ПРОВЕРКИ
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Item(BaseModel):
    name: str
    value: int

@app.get("/")
def root():
    return {"message": "РАБОТАЕТ!"}

@app.post("/test")
def test(item: Item):
    return {"received": item, "sum": item.value + 10}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8002)