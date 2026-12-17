from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Query

from app.dependencies import get_current_user, DBSession
from app.schemas.holder import HolderResponse, HolderCreate
from app.services.holder import HolderAlreadyExists, SectorNotExists, create_holder, list_holder

holder_router = APIRouter(prefix="/holders", tags=["HOLDERS"], dependencies=[Depends(get_current_user)])

@holder_router.post("/", status_code=201, response_model=HolderResponse)
async def create(db: DBSession, data: HolderCreate):
    try:
        return create_holder(db, data)
    except HolderAlreadyExists:
        raise HTTPException(status_code=409, detail="holder already exists")
    except SectorNotExists:
        raise HTTPException(status_code=404, detail="sector not exists")
    
@holder_router.get("/", status_code=200, response_model=list[HolderResponse])
async def list(
    db: DBSession,
    name: Annotated[str | None, Query(min_length=3, max_length=100)] = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 50
):
    return list_holder(db, name=name, skip=skip, limit=limit)