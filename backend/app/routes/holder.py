from fastapi import APIRouter, Depends, HTTPException

from app.dependencies import get_current_user, DBSession
from app.schemas.holder import HolderResponse, HolderCreate
from app.services.holder import HolderAlreadyExists, SectorNotExists, create_holder

holder_router = APIRouter(prefix="/holders", tags=["HOLDERS"], dependencies=[Depends(get_current_user)])

@holder_router.post("/", status_code=201, response_model=HolderResponse)
async def create(db: DBSession, data: HolderCreate):
    try:
        return create_holder(db, data)
    except HolderAlreadyExists:
        raise HTTPException(status_code=409, detail="holder already exists")
    except SectorNotExists:
        raise HTTPException(status_code=404, detail="sector not exists")