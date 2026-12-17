from typing import Annotated
from pydantic import BaseModel, StringConstraints

Name = Annotated[
    str,
    StringConstraints(
        min_length=3,
        max_length=100,
        strip_whitespace=True
    )
]

Rank = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=100,
        strip_whitespace=True
    )
]

class HolderCreate(BaseModel):
    name: Name
    rank: Rank
    sector_id: int
    
class HolderResponse(BaseModel):
    name: str
    rank: str
    sector_id: int