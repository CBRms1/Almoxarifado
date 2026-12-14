from fastapi import APIRouter, HTTPException

from app.schemas.user import UserCreate, UserResponse
from app.dependencies import DBSession
from app.services.user import create_user, NameAlreadyExists

user_router = APIRouter(prefix="/users", tags=["USERS"])

@user_router.post("/", response_model=UserResponse, status_code=201)
async def create(db: DBSession, data: UserCreate):
    try:
        return create_user(db, data)
    except NameAlreadyExists:
        raise HTTPException(
            status_code=409,
            detail="username already exists"
        )