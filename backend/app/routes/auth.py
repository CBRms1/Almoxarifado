from fastapi import APIRouter, HTTPException

from app.schemas.login import LoginResponse, Login
from app.dependencies import DBSession
from app.services.auth import authenticate, UserNotFound
from app.security import create_access_token

auth_router = APIRouter(prefix="/auth", tags=["AUTH"])
        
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