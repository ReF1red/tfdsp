from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import ValidationError
import models
import feedback_storage

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

@app.get("/html")
async def get_html():
    return FileResponse("index.html")

@app.post("/calculate")
async def calculate(num1: int, num2: int):
    return {"result": num1 + num2}

user_instance = models.User(name="Ivanovskii NIkita", id=1)

@app.get("/users")
async def get_user():
    return user_instance

@app.post("/user")
async def check_adult(user: models.UserWithAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

@app.post("/feedback_v1")
async def create_feedback(feedback: models.Feedback):
    feedback_storage.feedbacks.append(feedback)
    return {"message": f"Отзыв получен, пасиб {feedback.name}."}

@app.post("/feedback")
async def create_feedback_validated(feedback: models.FeedbackValidated):
    try:
        feedback_storage.feedbacks.append(feedback)
        return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())

@app.get("/feedbacks")
async def get_feedbacks():
    return feedback_storage.feedbacks