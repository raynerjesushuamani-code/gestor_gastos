import reflex as rx

from datetime import date, datetime
from sqlmodel import select

from gestor_gastos.models.movimiento import Movimiento
from gestor_gastos.models.categoria import Categoria
from gestor_gastos.models.presupuesto import Presupuesto
from gestor_gastos.models.alerta import Alerta
from gestor_gastos.states.login import LoginState


MESES = [
    "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]


class MovimientoState(LoginState):
    tipo: str = "gasto"
    monto: str = ""
    categoria_nombre: str = ""
    concepto: str = ""
    fecha: str = ""
    descripcion: str = ""
    es_recurrente: bool = False

    error_monto: str = ""
    error_categoria: str = ""
    error_concepto: str = ""
    error_fecha: str = ""
    loading: bool = False
    success_message: str = ""
    show_future_warning: bool = False

    categorias_gasto: list[dict] = []
    categoria_opciones: list[str] = []
    movimientos_recientes: list[dict] = []

    def _hoy(self) -> str:
        return date.today().strftime("%Y-%m-%d")

    def ir_a_movimientos(self):
        return rx.redirect("/movimientos")

    def ir_al_dashboard(self):
        return rx.redirect("/dashboard")

    def ir_a_ajustes(self):
        return rx.redirect("/ajustes")

    def cargar_categorias(self):
        with rx.session() as session:
            cats = session.exec(
                select(Categoria).where(Categoria.es_ingreso == False).order_by(Categoria.orden)
            ).all()
            self.categorias_gasto = [
                {"id": c.id, "nombre": c.nombre, "icono": c.icono or "📌", "color": c.color}
                for c in cats
            ]
            self.categoria_opciones = [c["nombre"] for c in self.categorias_gasto]

    def cargar_movimientos_recientes(self):
        if not self.user_id:
            return
        with rx.session() as session:
            movs = session.exec(
                select(Movimiento)
                .where(Movimiento.id_usuario == self.user_id)
                .order_by(Movimiento.fecha.desc(), Movimiento.id.desc())
                .limit(10)
            ).all()
            self.movimientos_recientes = [
                {
                    "id": m.id,
                    "tipo": m.tipo,
                    "monto": m.monto,
                    "concepto": m.concepto or "",
                    "fecha": m.fecha,
                    "id_categoria": m.id_categoria or 0,
                }
                for m in movs
            ]
            for mov in self.movimientos_recientes:
                if mov["id_categoria"]:
                    cat = session.exec(
                        select(Categoria).where(Categoria.id == mov["id_categoria"])
                    ).first()
                    mov["categoria_nombre"] = cat.nombre if cat else ""
                    mov["categoria_icono"] = cat.icono if cat and cat.icono else "📌"
                else:
                    mov["categoria_nombre"] = ""
                    mov["categoria_icono"] = "📌"

    def set_tipo(self, value: str):
        self.tipo = value
        self.error_monto = ""
        self.error_categoria = ""
        self.error_fecha = ""
        self.success_message = ""

    def set_monto(self, value: str):
        self.monto = value
        self.error_monto = ""

    def set_categoria_nombre(self, value: str):
        self.categoria_nombre = value
        self.error_categoria = ""

    def set_concepto(self, value: str):
        self.concepto = value

    def set_fecha(self, value: str):
        self.fecha = value
        self.error_fecha = ""

    def set_descripcion(self, value: str):
        self.descripcion = value

    def set_es_recurrente(self, value: bool):
        self.es_recurrente = value

    def reset_form(self):
        self.tipo = "gasto"
        self.monto = ""
        self.categoria_nombre = ""
        self.concepto = ""
        self.fecha = self._hoy()
        self.descripcion = ""
        self.es_recurrente = False
        self.error_monto = ""
        self.error_categoria = ""
        self.error_concepto = ""
        self.error_fecha = ""
        self.loading = False
        self.success_message = ""
        self.show_future_warning = False

    def load(self):
        self.success_message = ""
        self.fecha = self._hoy()
        self.cargar_categorias()
        self.cargar_movimientos_recientes()

    def registrar(self):
        self.success_message = ""
        self.error_monto = ""
        self.error_categoria = ""
        self.error_concepto = ""
        self.error_fecha = ""

        if not self.monto.strip():
            self.error_monto = "Ingresa un monto válido"
            yield
            return

        try:
            monto_val = float(self.monto.replace(",", "."))
            if monto_val <= 0:
                self.error_monto = "El monto debe ser mayor a 0"
                yield
                return
        except ValueError:
            self.error_monto = "Ingresa un monto válido"
            yield
            return

        if not self.fecha.strip():
            self.error_fecha = "Selecciona una fecha"
            yield
            return

        if self.tipo == "gasto" and not self.categoria_nombre:
            self.error_categoria = "Selecciona una categoría"
            yield
            return

        if self.tipo == "ingreso" and not self.concepto.strip():
            self.error_concepto = "Ingresa un concepto para este ingreso"
            yield
            return

        fecha_str = self.fecha
        try:
            partes = fecha_str.split("-")
            fecha_date = date(int(partes[0]), int(partes[1]), int(partes[2]))
            fecha_str = fecha_date.strftime("%Y-%m-%d")
        except (ValueError, IndexError):
            self.error_fecha = "Formato de fecha inválido"
            yield
            return

        if fecha_date > date.today():
            self.show_future_warning = True
        else:
            self.show_future_warning = False

        self.loading = True
        yield

        try:
            with rx.session() as session:
                cat_id = None
                if self.tipo == "gasto" and self.categoria_nombre:
                    cat = session.exec(
                        select(Categoria).where(Categoria.nombre == self.categoria_nombre)
                    ).first()
                    cat_id = cat.id if cat else None

                movimiento = Movimiento(
                    id_usuario=self.user_id,
                    tipo=self.tipo,
                    monto=monto_val,
                    id_categoria=cat_id if self.tipo == "gasto" else None,
                    concepto=self.concepto.strip() if self.tipo == "ingreso" else (self.descripcion.strip() or None),
                    fecha=fecha_str,
                    es_recurrente=self.es_recurrente if self.tipo == "ingreso" else False,
                )
                session.add(movimiento)
                session.commit()

                if self.tipo == "gasto" and cat_id:
                    self._verificar_presupuestos(session, monto_val, cat_id)

            self._recalcular_totales()
            self._cargar_movimientos_recientes_sync()

            if self.tipo == "gasto":
                self.success_message = "Gasto registrado correctamente"
            else:
                self.success_message = "Ingreso registrado correctamente"

            self.monto = ""
            self.categoria_nombre = ""
            self.concepto = ""
            self.descripcion = ""
            self.es_recurrente = False
            self.fecha = self._hoy()
            self.loading = False
            self.show_future_warning = False
            yield

        except Exception:
            self.loading = False
            if self.tipo == "gasto":
                self.error_monto = "Error de conexión. Verifica tu conexión e intenta de nuevo"
            else:
                self.error_concepto = "Error de conexión. Verifica tu conexión e intenta de nuevo"
            yield

    def _cargar_movimientos_recientes_sync(self):
        if not self.user_id:
            return
        with rx.session() as session:
            movs = session.exec(
                select(Movimiento)
                .where(Movimiento.id_usuario == self.user_id)
                .order_by(Movimiento.fecha.desc(), Movimiento.id.desc())
                .limit(10)
            ).all()
            self.movimientos_recientes = [
                {
                    "id": m.id,
                    "tipo": m.tipo,
                    "monto": m.monto,
                    "concepto": m.concepto or "",
                    "fecha": m.fecha,
                    "id_categoria": m.id_categoria or 0,
                }
                for m in movs
            ]
            for mov in self.movimientos_recientes:
                if mov["id_categoria"]:
                    cat = session.exec(
                        select(Categoria).where(Categoria.id == mov["id_categoria"])
                    ).first()
                    mov["categoria_nombre"] = cat.nombre if cat else ""
                    mov["categoria_icono"] = cat.icono if cat and cat.icono else "📌"
                else:
                    mov["categoria_nombre"] = ""
                    mov["categoria_icono"] = "📌"

    def _verificar_presupuestos(self, session, monto_gasto, cat_id):
        try:
            hoy = date.today()
            presupuestos = session.exec(
                select(Presupuesto).where(
                    Presupuesto.id_usuario == self.user_id,
                    Presupuesto.mes == hoy.month,
                    Presupuesto.anio == hoy.year,
                    Presupuesto.activo == True,
                    Presupuesto.id_categoria == cat_id,
                )
            ).all()

            total_gastado = 0.0
            gastos = session.exec(
                select(Movimiento).where(
                    Movimiento.id_usuario == self.user_id,
                    Movimiento.tipo == "gasto",
                    Movimiento.id_categoria == cat_id,
                )
            ).all()
            total_gastado = sum(g.monto for g in gastos)

            for p in presupuestos:
                if total_gastado >= p.limite_mensual:
                    alerta = Alerta(
                        id_usuario=self.user_id,
                        tipo="exceso_presupuesto",
                        mensaje=f"Has superado el presupuesto de {p.limite_mensual:.2f} para esta categoría",
                    )
                    session.add(alerta)
                elif total_gastado >= p.limite_mensual * 0.8:
                    alerta = Alerta(
                        id_usuario=self.user_id,
                        tipo="proximidad_presupuesto",
                        mensaje=f"Has alcanzado el {int(total_gastado/p.limite_mensual*100)}% de tu presupuesto para esta categoría",
                    )
                    session.add(alerta)
            session.commit()
        except Exception:
            pass
