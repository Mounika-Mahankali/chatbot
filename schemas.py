from pydantic import BaseModel, Field


class Register(BaseModel):
    username: str
    password: str = Field(min_length=6, max_length=72)


class Login(BaseModel):
    username: str
    password: str


class ChatRequest(BaseModel):
    user_id: int
    session_id: int
    message: str