from pydantic import BaseModel


class Register(BaseModel):
    username: str
    password: str


class Login(BaseModel):
    username: str
    password: str


class ChatRequest(BaseModel):
    session_id: int
    message: str