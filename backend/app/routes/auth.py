from fastapi import APIRouter, HTTPException

from app.schemas.user import UserResponse, UserCreate
from app.dependencies import DBSession
from app.services import create_user, NameAlreadyExists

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