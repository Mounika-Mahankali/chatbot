<<<<<<< HEAD
from pydantic import BaseModel
=======
from pydantic import BaseModel, Field
>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944


class Register(BaseModel):
    username: str
<<<<<<< HEAD
    password: str
=======
    password: str = Field(min_length=6, max_length=72)
>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944


class Login(BaseModel):
    username: str
    password: str


class ChatRequest(BaseModel):
<<<<<<< HEAD
=======
    user_id: int
>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944
    session_id: int
    message: str