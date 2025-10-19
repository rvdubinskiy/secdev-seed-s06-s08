
from pydantic import BaseModel, Field, field_validator
import re

class LoginRequest(BaseModel):
    # Добавлены ограничения длины и формата для безопасности
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=1, max_length=100)

    @field_validator('username')
    @classmethod
    def validate_username(cls, v: str) -> str:
        # Разрешены только буквенно-цифровые символы и underscore
        if not re.match(r'^[a-zA-Z0-9_]+$', v):
            raise ValueError('Username must contain only alphanumeric characters and underscore')
        return v

class Item(BaseModel):
    id: int
    name: str
    description: str | None = None
