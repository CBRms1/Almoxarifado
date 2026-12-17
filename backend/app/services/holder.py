from sqlalchemy.orm import Session

from app.models.holder import Holder
from app.schemas.holder import HolderCreate
from app.models.sector import Sector

class HolderAlreadyExists(Exception):
    pass

class SectorNotExists(Exception):
    pass

def create_holder(db: Session, data: HolderCreate) -> Holder:
    exists = db.query(Holder).filter(Holder.name==data.name).first()
    
    if exists:
        raise HolderAlreadyExists
    
    sector_exists = db.query(Sector).filter(Sector.id==data.sector_id).first()
    
    if not sector_exists:
        raise SectorNotExists
    
    holder = Holder(
        name=data.name,
        rank=data.rank,
        sector_id=data.sector_id
    )
    
    db.add(holder)
    db.commit()
    db.refresh(holder)
    
    return holder