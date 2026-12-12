from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    password: str = Field(min_length=3, max_length=255)

class UserResponse(BaseModel):
    id: int
    name: str
    
    model_config = {"from_attributes": True}