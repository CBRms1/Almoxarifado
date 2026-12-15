from fastapi import APIRouter, Depends, HTTPException

from app.dependencies import get_current_user, DBSession
from app.schemas.sector import SectorResponse, SectorCreate
from app.services.sector import create_sector, SectorAlreadyExists

sector_router = APIRouter(prefix="/sectors", tags=["SECTORS"], dependencies=[Depends(get_current_user)])

@sector_router.post("/", status_code=201, response_model=SectorResponse)
async def create(db: DBSession, data: SectorCreate):
    try:
        return create_sector(db, data)
    except SectorAlreadyExists:
        raise HTTPException(status_code=409, detail="sector already exists")