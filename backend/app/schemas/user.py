from typing import Annotated

from pydantic import BaseModel, Field

Name = Annotated[str, Field(min_length=3, max_length=100)]
Password = Annotated[str, Field(min_length=3, max_length=255)]

class UserCreate(BaseModel):
    name: Name
    password: Password

class UserResponse(BaseModel):
    id: int
    name: Name
    
    model_config = {"from_attributes": True}