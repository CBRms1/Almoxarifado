from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.retirada import Retirada
    from app.models.material import Material

class ItemRetirada(Base):
    __tablename__ = "itens_retirada"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    retirada_id: Mapped[int] = mapped_column(ForeignKey("retiradas.id", ondelete="RESTRICT"), index=True)
    material_id: Mapped[int] = mapped_column(ForeignKey("materiais.id", ondelete="RESTRICT"), index=True)
    quantidade: Mapped[int] = mapped_column(nullable=False)

    retirada: Mapped["Retirada"] = relationship(back_populates="itens")
    material: Mapped["Material"] = relationship(back_populates="itens")