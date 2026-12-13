from pydantic import BaseModel, Field

from app.models.enums import UnitType

class MaterialCreate(BaseModel):
    description: str = Field(min_length=3)
    unit: UnitType = UnitType.UN
    
class MaterialResponse(BaseModel):
    id: int
    description: str = Field(min_length=3)
    unit: UnitType = UnitType.UN
    
    model_config = {"from_attributes": True}