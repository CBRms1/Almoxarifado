from fastapi import APIRouter, HTTPException

from app.schemas.user import UserResponse, UserCreate
from app.schemas.login import LoginResponse, Login
from app.dependencies import DBSession
from app.services.auth import create_user, NameAlreadyExists, authenticate, UserNotFound
from app.security import create_access_token

auth_router = APIRouter(prefix="/auth", tags=["AUTH"])

@auth_router.post("/create", response_model=UserResponse, status_code=201)
async def create(db: DBSession, data: UserCreate):
    try:
        return create_user(db, data)
    except NameAlreadyExists:
        raise HTTPException(
            status_code=409,
            detail="username already exists"
        )
        
@auth_router.post("/login", response_model=LoginResponse)
async def Login(db: DBSession, data: Login):
    try:
        user = authenticate(db, data)
    except UserNotFound:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
        
    return {
        "access_token": create_access_token(user.id),
        "token_type": "Bearer"
    }