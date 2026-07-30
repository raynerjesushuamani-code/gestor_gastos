import reflex as rx
import sqlalchemy
from sqlmodel import Field


class Movimiento(rx.Model, table=True):
    __tablename__ = "movimientos"

    id: int | None = Field(default=None, primary_key=True)
    id_usuario: int = Field(nullable=False, foreign_key="usuarios.id")
    tipo: str = Field(nullable=False)
    monto: float = Field(nullable=False)
    id_categoria: int | None = Field(default=None, foreign_key="categorias.id")
    concepto: str | None = Field(default=None, max_length=300)
    fecha: str = Field(nullable=False)
    es_recurrente: bool = Field(default=False)
    id_recurrencia: int | None = Field(default=None, foreign_key="recurrencias.id")
    fecha_creacion: str = Field(default="CURRENT_TIMESTAMP")
    fecha_actualizacion: str | None = Field(default=None)

    __table_args__ = (
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("tipo IN ('gasto', 'ingreso')"),
            name="check_tipo_movimiento"
        ),
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("monto > 0"),
            name="check_monto_positivo"
        ),
    )
