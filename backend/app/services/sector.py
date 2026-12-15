from sqlalchemy.orm import Session

from app.schemas.sector import SectorCreate
from app.models.sector import Sector

class SectorAlreadyExists(Exception):
    pass

def create_sector(db: Session, data: SectorCreate) -> Sector:
    exists = db.query(Sector).filter(Sector.name==data.name).first()
    
    if exists:
        raise SectorAlreadyExists
    
    sector = Sector(
        name=data.name
    )
    
    db.add(sector)
    db.commit()
    db.refresh(sector)
    
    return sector