from sqlalchemy.orm import Session

from app.schemas.login import Login
from app.models.user import User
from app.security import verify_password

class UserNotFound(Exception):
    pass

def authenticate(db: Session, data: Login) -> User:
    user = db.query(User).filter(User.name==data.name).first()
    
    if not user:
        raise UserNotFound
    elif not verify_password(data.password, user.password):
        raise UserNotFound
    
    return user

