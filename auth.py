from fastapi import APIRouter, HTTPException
from passlib.context import CryptContext
from database import SessionLocal
from models import User
from schemas import Register, Login

<<<<<<< HEAD
from jose import jwt
from datetime import datetime, timedelta

=======
>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944
router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"])

<<<<<<< HEAD
SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"


def create_token(user_id: int):

    payload = {
        "user_id": user_id,
        "exp": datetime.utcnow() + timedelta(hours=2)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return token

=======
>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944

@router.post("/register")
def register(data: Register):

    db = SessionLocal()

    try:
<<<<<<< HEAD
        existing = db.query(User).filter(User.username == data.username).first()

        if existing:
=======
        existing_user = db.query(User).filter(User.username == data.username).first()

        if existing_user:
>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944
            raise HTTPException(status_code=400, detail="Username already exists")

        hashed = pwd_context.hash(data.password)

<<<<<<< HEAD
        user = User(username=data.username, password=hashed)
=======
        user = User(
            username=data.username,
            password=hashed
        )
>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944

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

<<<<<<< HEAD
        token = create_token(user.id)

        return {"access_token": token}
=======
        return {"user_id": user.id}
>>>>>>> 5cd8dac2e861c73c3d952ac5be5db0986e8d0944

    finally:
        db.close()