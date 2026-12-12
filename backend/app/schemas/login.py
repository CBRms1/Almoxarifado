from pydantic import BaseModel

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "Bearer"
    
    model_config = {'from_attributes': True}
    
class Login(BaseModel):
    name: str
    password: str