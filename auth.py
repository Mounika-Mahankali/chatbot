from fastapi import APIRouter, HTTPException
from passlib.context import CryptContext
from database import SessionLocal
from models import User
from schemas import Register, Login

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"])


@router.post("/register")
def register(data: Register):

    db = SessionLocal()

    try:
        existing_user = db.query(User).filter(User.username == data.username).first()

        if existing_user:
            raise HTTPException(status_code=400, detail="Username already exists")

        hashed = pwd_context.hash(data.password)

        user = User(
            username=data.username,
            password=hashed
        )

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

        return {"user_id": user.id}

    finally:
        db.close()