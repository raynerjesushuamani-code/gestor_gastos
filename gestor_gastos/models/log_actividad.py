import reflex as rx
import sqlalchemy
from sqlalchemy import JSON
from sqlmodel import Field


class LogActividad(rx.Model, table=True):
    __tablename__ = "log_actividad"

    id: int | None = Field(default=None, primary_key=True)
    id_usuario: int = Field(nullable=False, foreign_key="usuarios.id")
    accion: str = Field(nullable=False)
    tabla_afectada: str | None = Field(default=None, max_length=50)
    id_registro: int | None = Field(default=None)
    datos_previos: dict | None = Field(default=None, sa_type=JSON)
    datos_nuevos: dict | None = Field(default=None, sa_type=JSON)
    fecha: str = Field(default="CURRENT_TIMESTAMP")
    ip: str | None = Field(default=None, max_length=45)

    __table_args__ = (
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("accion IN ('crear', 'editar', 'eliminar', 'login', 'logout')"),
            name="check_accion"
        ),
    )
