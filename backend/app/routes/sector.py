from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Query

from app.dependencies import get_current_user, DBSession
from app.schemas.sector import SectorResponse, SectorCreate
from app.services.sector import create_sector, SectorAlreadyExists, list_sector

sector_router = APIRouter(prefix="/sectors", tags=["SECTORS"], dependencies=[Depends(get_current_user)])

@sector_router.post("/", status_code=201, response_model=SectorResponse)
async def create(db: DBSession, data: SectorCreate):
    try:
        return create_sector(db, data)
    except SectorAlreadyExists:
        raise HTTPException(status_code=409, detail="sector already exists")
    
@sector_router.get("/", status_code=200, response_model=list[SectorResponse])
async def list(
    db: DBSession,
    name: Annotated[str | None, Query(min_length=1, max_length=100)] = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 50
):
    return list_sector(db, name=name, skip=skip, limit=limit)