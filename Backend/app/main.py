"""
FastAPI application entrypoint.
Defines HTTP routes for authentication and wires middleware/dependencies.
"""

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.utils import hash_password, verify_password
from pydantic import BaseModel

app = FastAPI()

# CORS settings for local frontend development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    # Lightweight health check for monitoring and debugging.
    return {"status": "ok"}


class UserCreate(BaseModel):
    # Payload for signup requests.
    email: str
    password: str


class UserLogin(BaseModel):
    # Payload for login requests.
    email: str
    password: str


@app.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    # Reject duplicate emails.
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Store hashed password only.
    new_user = User(email=user.email,
                    hashed_password=hash_password(user.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User created successfully"}


@app.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    # Fetch the user by email and verify the password hash.
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=400, detail="Invalid email or password")

    return {"message": "Login successful", "email": db_user.email}
