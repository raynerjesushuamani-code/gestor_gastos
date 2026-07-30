import reflex as rx
from sqlmodel import Field


class Usuario(rx.Model, table=True):
    __tablename__ = "usuarios"

    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, nullable=False, max_length=100)
    password_hash: str = Field(nullable=False, max_length=255)
    fecha_registro: str = Field(default="CURRENT_TIMESTAMP")
    idioma: str = Field(default="es", max_length=2)
    moneda_default: str = Field(default="EUR", max_length=3)
    formato_fecha: str = Field(default="DD/MM/YYYY", max_length=10)
    hora_resumen_diario: str = Field(default="08:00:00")
    activo: bool = Field(default=True)
    fecha_baja: str | None = Field(default=None)
    token_recuperacion: str | None = Field(default=None, max_length=255)
    token_expiracion: str | None = Field(default=None)
