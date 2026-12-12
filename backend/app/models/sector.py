from typing import TYPE_CHECKING
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.holder import Holder
    from app.models.removal import Removal

class Sector(Base):
    __tablename__ = "sectors"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)

    holders: Mapped[list["Holder"]] = relationship(back_populates="sector")
    removals: Mapped[list["Removal"]] = relationship(back_populates="sector")