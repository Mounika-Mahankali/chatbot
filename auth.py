from fastapi import APIRouter, HTTPException
from passlib.context import CryptContext
from database import SessionLocal
from models import User
from schemas import Register, Login

from jose import jwt
from datetime import datetime, timedelta

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"])

SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"


def create_token(user_id: int):

    payload = {
        "user_id": user_id,
        "exp": datetime.utcnow() + timedelta(hours=2)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return token


@router.post("/register")
def register(data: Register):

    db = SessionLocal()

    try:
        existing = db.query(User).filter(User.username == data.username).first()

        if existing:
            raise HTTPException(status_code=400, detail="Username already exists")

        hashed = pwd_context.hash(data.password)

        user = User(username=data.username, password=hashed)

        db.add(user)
        db.commit()

        return {"message": "User created"}

    finally:
        db.close()


@router.post("/login")
def login(data: Login):

    db = SessionLocal()

    try:
        user = db.query(User).filter(User.username == data.username).first()

        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        if not pwd_context.verify(data.password, user.password):
            raise HTTPException(status_code=401, detail="Invalid password")

        token = create_token(user.id)

        return {"access_token": token}

    finally:
        db.close()