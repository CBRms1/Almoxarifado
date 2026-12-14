from sqlalchemy.orm import Session

from app.schemas.user import UserCreate
from app.security import hash_password
from app.models.user import User

class NameAlreadyExists(Exception):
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