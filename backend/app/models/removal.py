from datetime import date, time
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.enums import RemovalStatus

if TYPE_CHECKING:
    from app.models.holder import Holder
    from app.models.sector import Sector
    from app.models.user import User
    from app.models.removal_item import RemovalItem

class Removal(Base):
    __tablename__ = "removals"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    removal_date: Mapped[date]
    removal_time: Mapped[time]
    holder_id: Mapped[int] = mapped_column(ForeignKey("holders.id", ondelete="RESTRICT"), index=True)
    sector_id: Mapped[int] = mapped_column(ForeignKey("sectors.id", ondelete="RESTRICT"), index=True)
    responsible_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"), index=True)
    note: Mapped[str | None] = mapped_column(Text)
    status: Mapped[RemovalStatus] = mapped_column(default=RemovalStatus.EMITIDA, server_default=RemovalStatus.EMITIDA)

    holder: Mapped["Holder"] = relationship(back_populates="removals")
    sector: Mapped["Sector"] = relationship(back_populates="removals")
    responsible: Mapped["User"] = relationship(back_populates="removals")
    items: Mapped[list["RemovalItem"]] = relationship(
        back_populates="removal", cascade="all, delete-orphan"
    )