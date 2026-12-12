from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.removal import Removal
    from app.models.material import Material

class RemovalItem(Base):
    __tablename__ = "removal_items"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    removal_id: Mapped[int] = mapped_column(ForeignKey("removals.id", ondelete="RESTRICT"), index=True)
    material_id: Mapped[int] = mapped_column(ForeignKey("materials.id", ondelete="RESTRICT"), index=True)
    quantity: Mapped[int] = mapped_column(nullable=False)

    removal: Mapped["Removal"] = relationship(back_populates="items")
    material: Mapped["Material"] = relationship(back_populates="items")