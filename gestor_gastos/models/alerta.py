import reflex as rx
import sqlalchemy
from sqlmodel import Field


class Alerta(rx.Model, table=True):
    __tablename__ = "alertas"

    id: int | None = Field(default=None, primary_key=True)
    id_usuario: int = Field(nullable=False, foreign_key="usuarios.id")
    tipo: str = Field(nullable=False)
    mensaje: str = Field(nullable=False)
    fecha_generacion: str = Field(default="CURRENT_TIMESTAMP")
    fecha_envio: str | None = Field(default=None)
    leida: bool = Field(default=False)
    fecha_lectura: str | None = Field(default=None)
    id_referencia: int | None = Field(default=None)

    __table_args__ = (
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("tipo IN ('exceso_presupuesto', 'proximidad_presupuesto', 'deuda_vencida', 'resumen_diario')"),
            name="check_tipo_alerta"
        ),
    )
