"""
Файл: main.py
Задания: 1.2, 1.5, 2.1, 2.2
"""

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from models import UserWithAge, Feedback

# ============== СОЗДАЁМ ПРИЛОЖЕНИЕ ==============
app = FastAPI(
    title="FastAPI Контрольная работа",
    description="Решение заданий 1.2, 1.5, 2.1, 2.2",
    version="1.0.0"
)

# ============== ХРАНИЛИЩЕ ДАННЫХ ==============
feedbacks_db = []

# ============== ЗАДАНИЕ 1.2 ==============
@app.get("/")
async def get_html():
    return FileResponse("index.html")

# ============== ЗАДАНИЕ 1.5 ==============
@app.post("/user")
async def check_adult(user: UserWithAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# ============== ЗАДАНИЕ 2.1 ==============
@app.post("/feedback")
async def receive_feedback(feedback: Feedback):
    feedbacks_db.append(feedback)
    
    return {"message": f"Feedback received. Thank you, {feedback.name}."}

# ============== ЗАДАНИЕ 2.2 ==============
@app.post("/feedback/v2")
async def receive_feedback_v2(feedback: Feedback):
    feedbacks_db.append(feedback)
    
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

# ============== ДОПОЛНИТЕЛЬНЫЕ МАРШРУТЫ ==============
@app.get("/feedbacks")
async def get_all_feedbacks():
    return feedbacks_db

@app.get("/health")
async def health_check():
    return {
        "status": "ok", 
        "tasks": ["1.2", "1.5", "2.1", "2.2"],
        "feedbacks_count": len(feedbacks_db)
    }