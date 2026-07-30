import reflex as rx
import sqlalchemy
from sqlmodel import Field


class Recurrencia(rx.Model, table=True):
    __tablename__ = "recurrencias"

    id: int | None = Field(default=None, primary_key=True)
    id_usuario: int = Field(nullable=False, foreign_key="usuarios.id")
    tipo: str = Field(nullable=False)
    concepto: str = Field(nullable=False, max_length=300)
    monto: float = Field(nullable=False)
    fecha_inicio: str = Field(nullable=False)
    fecha_fin: str | None = Field(default=None)
    dia_mes: int = Field(default=1)
    activo: bool = Field(default=True)
    ultima_generacion: str | None = Field(default=None)
    fecha_creacion: str = Field(default="CURRENT_TIMESTAMP")

    __table_args__ = (
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("tipo IN ('ingreso')"),
            name="check_tipo_recurrencia"
        ),
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("monto > 0"),
            name="check_monto_recurrencia_positivo"
        ),
    )
