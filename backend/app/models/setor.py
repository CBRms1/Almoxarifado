from typing import TYPE_CHECKING
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.detentor import Detentor
    from app.models.retirada import Retirada

class Setor(Base):
    __tablename__ = "setores"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100), unique=True)

    detentores: Mapped[list["Detentor"]] = relationship(back_populates="setor")
    retiradas: Mapped[list["Retirada"]] = relationship(back_populates="setor")