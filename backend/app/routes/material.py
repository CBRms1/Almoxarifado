from typing import Annotated
from fastapi import APIRouter, HTTPException, Depends, Query

from app.dependencies import get_current_user, DBSession
from app.schemas.material import MaterialResponse, MaterialCreate
from app.services.material import MaterialAlreadyExists, create_material, list_material

material_router = APIRouter(prefix="/materials", tags=["MATERIALS"], dependencies=[Depends(get_current_user)])

@material_router.post("/", status_code=201, response_model=MaterialResponse)
async def create(db: DBSession, data: MaterialCreate):
    try:
        return create_material(db, data)
    except MaterialAlreadyExists:
        raise HTTPException(status_code=409, detail="Material already exists")
    
@material_router.get("/", status_code=200, response_model=list[MaterialResponse])
async def create(
    db: DBSession,
    description: Annotated[str | None, Query(min_length=1, max_length=255)] = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 50
):
    return list_material(db, description=description, skip=skip, limit=limit)