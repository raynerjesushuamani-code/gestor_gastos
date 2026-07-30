import reflex as rx
import sqlalchemy
from sqlmodel import Field


class Deuda(rx.Model, table=True):
    __tablename__ = "deudas"

    id: int | None = Field(default=None, primary_key=True)
    id_usuario: int = Field(nullable=False, foreign_key="usuarios.id")
    tipo: str = Field(nullable=False)
    persona: str = Field(nullable=False, max_length=100)
    monto: float = Field(nullable=False)
    fecha_limite: str = Field(nullable=False)
    descripcion: str | None = Field(default=None, max_length=300)
    estado: str = Field(default="pendiente")
    fecha_pago: str | None = Field(default=None)
    fecha_creacion: str = Field(default="CURRENT_TIMESTAMP")
    fecha_actualizacion: str | None = Field(default=None)

    __table_args__ = (
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("tipo IN ('debo', 'me_deben')"),
            name="check_tipo_deuda"
        ),
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("monto > 0"),
            name="check_monto_deuda_positivo"
        ),
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("estado IN ('pendiente', 'pagada')"),
            name="check_estado_deuda"
        ),
    )
