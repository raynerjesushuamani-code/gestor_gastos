import reflex as rx
from sqlmodel import Field


class Categoria(rx.Model, table=True):
    __tablename__ = "categorias"

    id: int | None = Field(default=None, primary_key=True)
    nombre: str = Field(unique=True, nullable=False, max_length=50)
    icono: str | None = Field(default=None, max_length=50)
    color: str = Field(default="#4CAF50", max_length=7)
    es_ingreso: bool = Field(default=False)
    orden: int = Field(default=999)
