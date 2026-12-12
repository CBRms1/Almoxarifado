from typing import TYPE_CHECKING
from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.enums import UnidadeType

if TYPE_CHECKING:
    from app.models.item_retirada import ItemRetirada

class Material(Base):
    __tablename__ = "materiais"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    descricao: Mapped[str] = mapped_column(Text)
    unidade: Mapped[UnidadeType] = mapped_column(default=UnidadeType.UN)

    itens: Mapped[list["ItemRetirada"]] = relationship(back_populates="material")