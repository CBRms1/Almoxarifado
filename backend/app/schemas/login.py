from pydantic import BaseModel

class LoginResponse(BaseModel):
    id: int
    name: str
    
    model_config = {'from_attributes': True}
    
class Login(BaseModel):
    name: str
    password: str