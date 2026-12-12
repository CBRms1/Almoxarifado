from typing import TYPE_CHECKING
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.setor import Setor
    from app.models.retirada import Retirada

class Detentor(Base):
    __tablename__ = "detentores"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    posto: Mapped[str] = mapped_column(String(100), nullable=False)
    setor_id: Mapped[int] = mapped_column(ForeignKey("setores.id", ondelete="RESTRICT"), index=True)

    setor: Mapped["Setor"] = relationship(back_populates="detentores")
    retiradas: Mapped[list["Retirada"]] = relationship(back_populates="detentor")