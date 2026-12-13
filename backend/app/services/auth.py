from sqlalchemy.orm import Session

from app.schemas.user import UserCreate
from app.schemas.login import Login
from app.models.user import User
from app.security import hash_password, verify_password
from app.schemas.material import MaterialCreate
from app.models.material import Material

class NameAlreadyExists(Exception):
    pass

class UserNotFound(Exception):
    pass

def create_user(db: Session, data: UserCreate) -> User:
    exists = db.query(User).filter(User.name==data.name).first()
    
    if exists:
        raise NameAlreadyExists
    
    password_hashed = hash_password(data.password)
    user = User(
        name=data.name,
        password=password_hashed
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user

def authenticate(db: Session, data: Login) -> User:
    user = db.query(User).filter(User.name==data.name).first()
    
    if not user:
        raise UserNotFound
    elif not verify_password(data.password, user.password):
        raise UserNotFound
    
    return user

