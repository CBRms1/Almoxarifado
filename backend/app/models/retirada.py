from datetime import date, time
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.enums import RetiradaStatus

if TYPE_CHECKING:
    from app.models.detentor import Detentor
    from app.models.setor import Setor
    from app.models.usuario import Usuario
    from app.models.item_retirada import ItemRetirada

class Retirada(Base):
    __tablename__ = "retiradas"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    data_retirada: Mapped[date]
    hora_retirada: Mapped[time]
    detentor_id: Mapped[int] = mapped_column(ForeignKey("detentores.id", ondelete="RESTRICT"), index=True)
    setor_id: Mapped[int] = mapped_column(ForeignKey("setores.id", ondelete="RESTRICT"), index=True)
    responsavel_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id", ondelete="RESTRICT"), index=True)
    observacao: Mapped[str | None] = mapped_column(Text)
    status: Mapped[RetiradaStatus] = mapped_column(default=RetiradaStatus.EMITIDA)

    detentor: Mapped["Detentor"] = relationship(back_populates="retiradas")
    setor: Mapped["Setor"] = relationship(back_populates="retiradas")
    responsavel: Mapped["Usuario"] = relationship(back_populates="retiradas")
    itens: Mapped[list["ItemRetirada"]] = relationship(
        back_populates="retirada", cascade="all, delete-orphan"
    )