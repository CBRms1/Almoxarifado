from fastapi import APIRouter, HTTPException, Depends

from app.dependencies import get_current_user, DBSession
from app.schemas.material import MaterialResponse, MaterialCreate
from app.services.material import MaterialAlreadyExists, create_material

material_router = APIRouter(prefix="/material", tags=["MATERIAL"], dependencies=[Depends(get_current_user)])

@material_router.post("/create", status_code=201, response_model=MaterialResponse)
async def create(db: DBSession, data: MaterialCreate):
    try:
        return create_material(db, data)
    except MaterialAlreadyExists:
        raise HTTPException(status_code=409, detail="Material already exists")