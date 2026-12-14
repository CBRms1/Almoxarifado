from typing import Annotated
from fastapi import APIRouter, HTTPException, Depends

from app.schemas.user import UserCreate, UserResponse
from app.dependencies import DBSession, get_current_user
from app.services.user import create_user, NameAlreadyExists
from app.models.user import User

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
        
@user_router.get("/me", response_model=UserResponse, status_code=200)
async def read_current_user(current_user: Annotated[User, Depends(get_current_user)]):
    return current_user