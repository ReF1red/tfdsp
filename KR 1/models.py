from pydantic import BaseModel, Field, field_validator
import re

# Задание 1.4
class User(BaseModel):
    name: str
    id: int

# Задание 1.5
class UserWithAge(BaseModel):
    name: str
    age: int

# Задание 2.1
class Feedback(BaseModel):
    name: str
    message: str

# Задание 2.2
class FeedbackValidated(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def check_bad_words(cls, v: str) -> str:
        bad_words = ["кринж", "рофл", "вайб"]
        pattern = re.compile("|".join(bad_words), re.IGNORECASE)
        if pattern.search(v):
            raise ValueError("Использование недопустимых слов")
        return v