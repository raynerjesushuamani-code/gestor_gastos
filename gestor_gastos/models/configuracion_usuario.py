import reflex as rx
import sqlalchemy
from sqlmodel import Field


class ConfiguracionUsuario(rx.Model, table=True):
    __tablename__ = "configuracion_usuario"

    id: int | None = Field(default=None, primary_key=True)
    id_usuario: int = Field(nullable=False, unique=True, foreign_key="usuarios.id")
    moneda: str = Field(default="EUR", max_length=3)
    idioma: str = Field(default="es", max_length=2)
    formato_fecha: str = Field(default="DD/MM/YYYY", max_length=10)
    notificaciones_activas: bool = Field(default=True)
    hora_resumen: str = Field(default="08:00:00")
    recibir_resumen_diario: bool = Field(default=True)
    token_push: str | None = Field(default=None, max_length=255)
    plataforma: str | None = Field(default=None)

    __table_args__ = (
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("plataforma IN ('android', 'ios', 'web') OR plataforma IS NULL"),
            name="check_plataforma"
        ),
    )
