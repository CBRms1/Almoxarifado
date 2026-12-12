from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends

from app.database import SessionLocal

def get_session() -> object:
    with SessionLocal() as session:
        yield session
        
DBSession = Annotated[Session, Depends(get_session)]