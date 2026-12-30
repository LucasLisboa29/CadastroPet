from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey


class Base(DeclarativeBase):
    pass

class Tutor(Base):
    __tablename__ = "tutores"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    telefone: Mapped[str | None]
    pets: Mapped[list["Pet"]] = relationship(back_populates="tutor")

class Pet(Base):
    __tablename__ = "pets"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    especie: Mapped[str]
    raca: Mapped[str | None]
    idade: Mapped[int]
    tutor_id: Mapped[int] = mapped_column(ForeignKey("tutores.id"))
    tutor: Mapped["Tutor"] = relationship(back_populates="pets")
