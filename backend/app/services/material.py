from sqlalchemy.orm import Session

from app.schemas.material import MaterialCreate
from app.models.material import Material

class MaterialAlreadyExists(Exception):
    pass

def create_material(db: Session, data: MaterialCreate) -> Material:
    exists = db.query(Material).filter(Material.description==data.description).first()
    
    if exists:
        raise MaterialAlreadyExists
    
    material = Material(
        description=data.description,
        unit=data.unit
    )
    
    db.add(material)
    db.commit()
    db.refresh(material)
    
    return material