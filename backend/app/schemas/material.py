from typing import Annotated
from pydantic import BaseModel, StringConstraints

from app.models.enums import UnitType

Description = Annotated[
    str,
    StringConstraints(min_length=3, strip_whitespace=True, to_lower=True)
]

class MaterialCreate(BaseModel):
    description: Description
    unit: UnitType = UnitType.UN
    
class MaterialResponse(BaseModel):
    id: int
    description: str
    unit: UnitType = UnitType.UN
    
    model_config = {"from_attributes": True}