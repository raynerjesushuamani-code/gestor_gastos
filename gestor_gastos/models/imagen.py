import reflex as rx
from sqlmodel import Field


class Imagen(rx.Model, table=True):
    __tablename__ = "imagenes"

    id: int | None = Field(default=None, primary_key=True)
    id_movimiento: int = Field(nullable=False, foreign_key="movimientos.id")
    url: str = Field(nullable=False, max_length=500)
    nombre_archivo: str | None = Field(default=None, max_length=255)
    tamanio_bytes: int | None = Field(default=None)
    fecha_subida: str = Field(default="CURRENT_TIMESTAMP")
    orden: int = Field(default=0)
