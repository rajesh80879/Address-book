from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas import LoginRequest
from ..models import User
from ..db import get_session
from ..auth import (
    create_refresh_token,
    hash_password,
    verify_password,
    create_access_token,
    verify_token,
)
from ..logger import success_logger

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/register", status_code=201)
def register_user(
    username: str, email: str, password: str, session: Session = Depends(get_session)
):
    existing = session.exec(select(User).where(User.username == username)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed = hash_password(password)
    user = User(username=username, email=email, hashed_password=hashed)
    session.add(user)
    session.commit()
    session.refresh(user)
    success_logger.info(f"User registered: {user.username}")
    return {"message": "User registered successfully"}


@router.post("/login")
def login_user(data: LoginRequest, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.username == data.username)).first()
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    access_token = create_access_token({"sub": user.username})
    refresh_token = create_refresh_token({"sub": user.username})

    success_logger.info(f"User logged in: {user.username}")
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "expires_in_minutes": 60,
    }


@router.post("/refresh")
def refresh_token(refresh_token: str):
    payload = verify_token(refresh_token, "refresh")
    new_access = create_access_token({"sub": payload["sub"]})
    return {"access_token": new_access, "token_type": "bearer"}


@router.post("/logout")
def logout_user():
    # With JWT, logout is client-side (token expires)
    return {"message": "Logout successful (discard token client-side)"}
