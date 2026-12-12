from typing import TYPE_CHECKING
from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.enums import UnitType

if TYPE_CHECKING:
    from app.models.removal_item import RemovalItem

class Material(Base):
    __tablename__ = "materials"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    description: Mapped[str] = mapped_column(Text)
    unit: Mapped[UnitType] = mapped_column(default=UnitType.UN, server_default=UnitType.UN)

    items: Mapped[list["RemovalItem"]] = relationship(back_populates="material")