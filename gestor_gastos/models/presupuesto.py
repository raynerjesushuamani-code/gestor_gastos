import reflex as rx
import sqlalchemy
from sqlmodel import Field


class Presupuesto(rx.Model, table=True):
    __tablename__ = "presupuestos"

    id: int | None = Field(default=None, primary_key=True)
    id_usuario: int = Field(nullable=False, foreign_key="usuarios.id")
    id_categoria: int = Field(nullable=False, foreign_key="categorias.id")
    limite_mensual: float = Field(nullable=False)
    mes: int = Field(nullable=False)
    anio: int = Field(nullable=False)
    activo: bool = Field(default=True)
    fecha_creacion: str = Field(default="CURRENT_TIMESTAMP")

    __table_args__ = (
        sqlalchemy.UniqueConstraint("id_usuario", "id_categoria", "mes", "anio", name="uq_usuario_categoria_mes_anio"),
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("limite_mensual > 0"),
            name="check_limite_positivo"
        ),
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("mes BETWEEN 1 AND 12"),
            name="check_mes_rango"
        ),
        sqlalchemy.CheckConstraint(
            sqlalchemy.text("anio >= 2000"),
            name="check_anio_minimo"
        ),
    )
