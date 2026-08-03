import reflex as rx

from datetime import date
from sqlmodel import select

from gestor_gastos.models.movimiento import Movimiento
from gestor_gastos.models.categoria import Categoria
from gestor_gastos.states.login import LoginState


class CategoriasState(LoginState):
    resumen_categorias: list[dict] = []
    total_gastos_categorias: float = 0.0
    hay_gastos: bool = False

    mostrar_movimientos: bool = False
    categoria_activa: dict = {}
    movimientos_categoria: list[dict] = []

    @rx.var
    def pie_gradient(self) -> str:
        stops = []
        start = 0.0
        for c in self.resumen_categorias:
            pct = float(c.get("porcentaje", 0.0))
            if pct <= 0:
                continue
            end = start + pct
            stops.append(f"{c.get('color', '#94A3B8')} {start:.2f}% {end:.2f}%")
            start = end
        if not stops:
            return "conic-gradient(#E2E8F0 0% 100%)"
        return "conic-gradient(" + ", ".join(stops) + ")"

    @rx.var
    def cantidad_categorias(self) -> int:
        return len(self.resumen_categorias)

    def ir_a_categorias(self):
        return rx.redirect("/categorias")

    def ir_al_dashboard(self):
        return rx.redirect("/dashboard")

    def ir_a_movimientos(self):
        return rx.redirect("/movimientos")

    def ir_a_ajustes(self):
        return rx.redirect("/ajustes")

    def load(self):
        self.cargar_resumen()

    def cargar_resumen(self):
        if not self.user_id:
            return
        hoy = date.today()
        if not self.mes_actual:
            self.mes_actual = hoy.month
        if not self.anio_actual:
            self.anio_actual = hoy.year

        with rx.session() as session:
            cats = session.exec(select(Categoria).order_by(Categoria.orden)).all()
            cats_por_id = {c.id: c for c in cats}

            movs = session.exec(
                select(Movimiento).where(
                    Movimiento.id_usuario == self.user_id,
                    Movimiento.tipo == "gasto",
                    Movimiento.fecha.like(f"{self.anio_actual:04d}-{self.mes_actual:02d}%"),
                )
            ).all()

            por_cat: dict[int, float] = {}
            for m in movs:
                if m.id_categoria:
                    por_cat[m.id_categoria] = por_cat.get(m.id_categoria, 0.0) + m.monto

            total = sum(por_cat.values())
            fila = []
            for cat_id, monto in por_cat.items():
                c = cats_por_id.get(cat_id)
                if not c:
                    continue
                fila.append({
                    "id": c.id,
                    "nombre": c.nombre,
                    "icono": c.icono or "📌",
                    "color": c.color,
                    "total": round(monto, 2),
                    "porcentaje": round(monto / total * 100, 1) if total else 0.0,
                })
            fila.sort(key=lambda x: x["total"], reverse=True)

            self.total_gastos_categorias = round(total, 2)
            self.hay_gastos = bool(fila)
            self.resumen_categorias = fila
            self.movimientos_categoria = []
            self.mostrar_movimientos = False

    def mes_anterior(self):
        self.mes_actual -= 1
        if self.mes_actual < 1:
            self.mes_actual = 12
            self.anio_actual -= 1
        self.cargar_resumen()

    def mes_siguiente(self):
        self.mes_actual += 1
        if self.mes_actual > 12:
            self.mes_actual = 1
            self.anio_actual += 1
        self.cargar_resumen()

    def ver_movimientos(self, cat_id: int):
        if not cat_id:
            return
        with rx.session() as session:
            cat = session.get(Categoria, cat_id)
            movs = session.exec(
                select(Movimiento).where(
                    Movimiento.id_usuario == self.user_id,
                    Movimiento.tipo == "gasto",
                    Movimiento.id_categoria == cat_id,
                    Movimiento.fecha.like(f"{self.anio_actual:04d}-{self.mes_actual:02d}%"),
                ).order_by(Movimiento.fecha.desc(), Movimiento.id.desc())
            ).all()
            self.categoria_activa = {
                "id": cat.id,
                "nombre": cat.nombre,
                "icono": cat.icono or "📌",
                "color": cat.color,
            }
            self.movimientos_categoria = [
                {
                    "id": m.id,
                    "monto": m.monto,
                    "concepto": m.concepto or "",
                    "fecha": m.fecha,
                }
                for m in movs
            ]
        self.mostrar_movimientos = True

    def cerrar_movimientos(self):
        self.mostrar_movimientos = False
        self.movimientos_categoria = []
        self.categoria_activa = {}
