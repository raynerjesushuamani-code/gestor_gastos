import asyncio
import reflex as rx

from datetime import date, datetime
from sqlmodel import select, or_

from gestor_gastos.models.movimiento import Movimiento
from gestor_gastos.models.categoria import Categoria
from gestor_gastos.models.presupuesto import Presupuesto
from gestor_gastos.models.alerta import Alerta
from gestor_gastos.models.recurrencia import Recurrencia
from gestor_gastos.states.login import LoginState


RECURRENCIA_INTERVALO_SEG = 3600


MESES = [
    "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]

LIMITE_PAGINA = 20

MESES_OPCIONES = ["Todos los meses"] + MESES[1:]

ANIOS_OPCIONES = ["Todos los años"] + [str(a) for a in range(2020, date.today().year + 1)]

OPCIONES_ORDEN = [
    "Fecha (más reciente)",
    "Fecha (más antiguo)",
    "Monto (mayor a menor)",
    "Monto (menor a mayor)",
    "Categoría (A-Z)",
    "Categoría (Z-A)",
]

ORDEN_MAP = {
    "Fecha (más reciente)": ("fecha", "desc"),
    "Fecha (más antiguo)": ("fecha", "asc"),
    "Monto (mayor a menor)": ("monto", "desc"),
    "Monto (menor a mayor)": ("monto", "asc"),
    "Categoría (A-Z)": ("categoria", "asc"),
    "Categoría (Z-A)": ("categoria", "desc"),
}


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
    show_future_warning: bool = False

    categorias_gasto: list[dict] = []
    categoria_opciones: list[str] = []
    movimientos_recientes: list[dict] = []

    filtro_mes: int = 0
    filtro_anio: int = 0
    filtro_tipo: str = "todos"
    filtro_categoria: str = "Todas"
    filtro_desde: str = ""
    filtro_hasta: str = ""
    busqueda: str = ""
    orden: str = "Fecha (más reciente)"
    categoria_filtro_opciones: list[str] = ["Todas"]

    movimientos_filtrados: list[dict] = []
    total_ingresos_filtrados: float = 0.0
    total_gastos_filtrados: float = 0.0
    saldo_filtrado: float = 0.0
    cargando_mas: bool = False
    tiene_mas_filtrados: bool = False
    hay_movimientos_filtrados: bool = False

    mostrar_detalle: bool = False
    detalle_actual: dict = {}

    editando_id: int = 0
    mostrar_confirmar_cancelar: bool = False

    mostrar_confirmar_eliminar: bool = False
    eliminar_actual: dict = {}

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
        self._reset_formulario()
        self.editando_id = 0
        self.mostrar_confirmar_cancelar = False
        self.loading = False
        self.success_message = ""

    def load(self):
        self.success_message = ""
        self.fecha = self._hoy()
        self.cargar_categorias()
        self.cargar_movimientos_recientes()
        self._inicializar_filtros()
        self._cargar_filtro_categorias()
        self.cargar_movimientos_filtrados()

    def _inicializar_filtros(self):
        hoy = date.today()
        if self.filtro_mes == 0:
            self.filtro_mes = hoy.month
        if self.filtro_anio == 0:
            self.filtro_anio = hoy.year

    def _cargar_filtro_categorias(self):
        with rx.session() as session:
            cats = session.exec(select(Categoria).order_by(Categoria.orden)).all()
            self.categoria_filtro_opciones = ["Todas"] + [c.nombre for c in cats]

    def _obtener_filtrados(self):
        fila = []
        total_i = 0.0
        total_g = 0.0
        if not self.user_id:
            return fila, total_i, total_g
        with rx.session() as session:
            cats_por_id = {c.id: c for c in session.exec(select(Categoria)).all()}

            query = select(Movimiento).where(Movimiento.id_usuario == self.user_id)

            if self.filtro_tipo != "todos":
                query = query.where(Movimiento.tipo == self.filtro_tipo)

            if self.filtro_mes and self.filtro_anio:
                query = query.where(
                    Movimiento.fecha.like(f"{self.filtro_anio:04d}-{self.filtro_mes:02d}%")
                )

            if self.filtro_desde:
                query = query.where(Movimiento.fecha >= self.filtro_desde)
            if self.filtro_hasta:
                query = query.where(Movimiento.fecha <= self.filtro_hasta)

            term = self.busqueda.strip()
            if term:
                cat_ids = [
                    c.id
                    for c in cats_por_id.values()
                    if term.lower() in (c.nombre or "").lower()
                ]
                if cat_ids:
                    query = query.where(
                        or_(
                            Movimiento.concepto.like(f"%{term}%"),
                            Movimiento.id_categoria.in_(cat_ids),
                        )
                    )
                else:
                    query = query.where(Movimiento.concepto.like(f"%{term}%"))

            if self.filtro_categoria != "Todas":
                cat_match = next(
                    (c for c in cats_por_id.values() if c.nombre == self.filtro_categoria),
                    None,
                )
                if cat_match:
                    query = query.where(Movimiento.id_categoria == cat_match.id)

            movs = session.exec(query).all()

            for m in movs:
                if m.tipo == "ingreso":
                    total_i += m.monto
                else:
                    total_g += m.monto
                cat = cats_por_id.get(m.id_categoria) if m.id_categoria else None
                fila.append({
                    "id": m.id,
                    "tipo": m.tipo,
                    "monto": m.monto,
                    "concepto": m.concepto or "",
                    "fecha": m.fecha,
                    "categoria_nombre": cat.nombre if cat else "",
                    "categoria_icono": cat.icono if cat and cat.icono else "📌",
                    "es_recurrente": bool(m.es_recurrente),
                })

            campo, direccion = ORDEN_MAP.get(self.orden, ("fecha", "desc"))
            reverse = direccion == "desc"
            if campo == "monto":
                fila.sort(key=lambda x: x["monto"], reverse=reverse)
            elif campo == "categoria":
                fila.sort(
                    key=lambda x: (x["categoria_nombre"].lower(), x["fecha"]),
                    reverse=reverse,
                )
            else:
                fila.sort(key=lambda x: (x["fecha"], x["id"]), reverse=reverse)

            return fila, total_i, total_g

    def cargar_movimientos_filtrados(self):
        fila, total_i, total_g = self._obtener_filtrados()
        self.total_ingresos_filtrados = round(total_i, 2)
        self.total_gastos_filtrados = round(total_g, 2)
        self.saldo_filtrado = round(total_i - total_g, 2)
        self.hay_movimientos_filtrados = bool(fila)
        self.movimientos_filtrados = fila[:LIMITE_PAGINA]
        self.tiene_mas_filtrados = len(fila) > LIMITE_PAGINA

    def cargar_mas_filtrados(self):
        self.cargando_mas = True
        yield
        try:
            fila, _, _ = self._obtener_filtrados()
            actual = len(self.movimientos_filtrados)
            self.movimientos_filtrados = fila[: actual + LIMITE_PAGINA]
            self.tiene_mas_filtrados = len(fila) > len(self.movimientos_filtrados)
        finally:
            self.cargando_mas = False
            yield

    def set_filtro_mes(self, value: str):
        self.filtro_mes = MESES.index(value) if value in MESES else 0
        yield
        self.cargar_movimientos_filtrados()

    def set_filtro_anio(self, value: str):
        self.filtro_anio = int(value) if value.isdigit() else 0
        yield
        self.cargar_movimientos_filtrados()

    def set_filtro_tipo(self, value: str):
        self.filtro_tipo = value
        yield
        self.cargar_movimientos_filtrados()

    def set_filtro_categoria(self, value: str):
        self.filtro_categoria = value
        yield
        self.cargar_movimientos_filtrados()

    def set_filtro_desde(self, value: str):
        self.filtro_desde = value
        yield
        self.cargar_movimientos_filtrados()

    def set_filtro_hasta(self, value: str):
        self.filtro_hasta = value
        yield
        self.cargar_movimientos_filtrados()

    def set_busqueda(self, value: str):
        self.busqueda = value
        yield
        self.cargar_movimientos_filtrados()

    def set_orden(self, value: str):
        self.orden = value
        yield
        self.cargar_movimientos_filtrados()

    def reset_filtros(self):
        hoy = date.today()
        self.filtro_mes = hoy.month
        self.filtro_anio = hoy.year
        self.filtro_tipo = "todos"
        self.filtro_categoria = "Todas"
        self.filtro_desde = ""
        self.filtro_hasta = ""
        self.busqueda = ""
        self.orden = "Fecha (más reciente)"
        yield
        self.cargar_movimientos_filtrados()

    def abrir_detalle(self, mov_id: int):
        if not mov_id:
            return
        with rx.session() as session:
            m = session.get(Movimiento, mov_id)
            if not m or m.id_usuario != self.user_id:
                return
            cat = None
            if m.id_categoria:
                cat = session.get(Categoria, m.id_categoria)
            self.detalle_actual = {
                "id": m.id,
                "tipo": m.tipo,
                "monto": m.monto,
                "concepto": m.concepto or "",
                "fecha": m.fecha,
                "categoria_nombre": cat.nombre if cat else "",
                "categoria_icono": cat.icono if cat and cat.icono else "📌",
                "es_recurrente": bool(m.es_recurrente),
            }
        self.mostrar_detalle = True

    def cerrar_detalle(self):
        self.mostrar_detalle = False
        self.detalle_actual = {}

    def ir_al_formulario(self):
        return rx.call_script(
            "document.getElementById('formulario-movimiento')?.scrollIntoView({behavior:'smooth'})"
        )

    def _validar(self):
        self.error_monto = ""
        self.error_categoria = ""
        self.error_concepto = ""
        self.error_fecha = ""

        if not self.monto.strip():
            self.error_monto = "Ingresa un monto válido"
            return None

        try:
            monto_val = float(self.monto.replace(",", "."))
            if monto_val <= 0:
                self.error_monto = "El monto debe ser mayor a 0"
                return None
        except ValueError:
            self.error_monto = "Ingresa un monto válido"
            return None

        if not self.fecha.strip():
            self.error_fecha = "Selecciona una fecha"
            return None

        if self.tipo == "gasto" and not self.categoria_nombre:
            self.error_categoria = "Selecciona una categoría"
            return None

        if self.tipo == "ingreso" and not self.concepto.strip():
            self.error_concepto = "Ingresa un concepto para este ingreso"
            return None

        try:
            partes = self.fecha.split("-")
            fecha_date = date(int(partes[0]), int(partes[1]), int(partes[2]))
        except (ValueError, IndexError):
            self.error_fecha = "Formato de fecha inválido"
            return None

        if fecha_date > date.today():
            self.show_future_warning = True
        else:
            self.show_future_warning = False

        return monto_val, fecha_date.strftime("%Y-%m-%d")

    def registrar(self):
        self.success_message = ""
        validacion = self._validar()
        if validacion is None:
            yield
            return
        monto_val, fecha_str = validacion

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
                session.flush()

                if self.tipo == "ingreso" and self.es_recurrente:
                    self._crear_recurrencia(session, movimiento, monto_val)

                session.commit()

                if self.tipo == "gasto" and cat_id:
                    self._verificar_presupuestos(session, monto_val, cat_id)

            self._recalcular_totales()
            self._cargar_movimientos_recientes_sync()
            self.cargar_movimientos_filtrados()

            if self.tipo == "gasto":
                self.success_message = "Gasto registrado correctamente"
            else:
                self.success_message = "Ingreso registrado correctamente"

            self._reset_formulario()
            self.loading = False
            yield

        except Exception:
            self.loading = False
            if self.tipo == "gasto":
                self.error_monto = "Error de conexión. Verifica tu conexión e intenta de nuevo"
            else:
                self.error_concepto = "Error de conexión. Verifica tu conexión e intenta de nuevo"
            yield

    def _crear_recurrencia(self, session, movimiento, monto_val):
        recurrencia = Recurrencia(
            id_usuario=self.user_id,
            tipo="ingreso",
            concepto=self.concepto.strip(),
            monto=monto_val,
            fecha_inicio=movimiento.fecha,
            dia_mes=1,
            activo=True,
            ultima_generacion=movimiento.fecha,
        )
        session.add(recurrencia)
        session.flush()
        movimiento.id_recurrencia = recurrencia.id

    def _desactivar_recurrencia(self, session, movimiento):
        if movimiento.id_recurrencia:
            recurrencia = session.get(Recurrencia, movimiento.id_recurrencia)
            if recurrencia:
                recurrencia.activo = False
                session.add(recurrencia)
            movimiento.id_recurrencia = None

    def _reset_formulario(self):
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
        self.show_future_warning = False

    @rx.event(stop_propagation=True)
    def abrir_edicion(self, mov_id: int):
        if not mov_id:
            return
        with rx.session() as session:
            m = session.get(Movimiento, mov_id)
            if not m or m.id_usuario != self.user_id:
                return
            cat_nombre = ""
            if m.id_categoria:
                cat = session.get(Categoria, m.id_categoria)
                cat_nombre = cat.nombre if cat else ""
            if m.tipo == "gasto":
                self.concepto = ""
                self.descripcion = m.concepto or ""
            else:
                self.concepto = m.concepto or ""
                self.descripcion = ""
            self.tipo = m.tipo
            self.monto = f"{m.monto:.2f}".rstrip("0").rstrip(".")
            self.categoria_nombre = cat_nombre
            self.fecha = m.fecha
            self.es_recurrente = bool(m.es_recurrente)
            self.editando_id = m.id
            self.success_message = ""
            self.error_monto = ""
            self.error_categoria = ""
            self.error_concepto = ""
            self.error_fecha = ""
            self.show_future_warning = False
            self.mostrar_detalle = False
        return rx.call_script(
            "document.getElementById('formulario-movimiento')?.scrollIntoView({behavior:'smooth'})"
        )

    def cancelar_edicion(self):
        self.editando_id = 0
        self.mostrar_confirmar_cancelar = False
        self._reset_formulario()

    def pedir_confirmacion_cancelar(self):
        if self.editando_id:
            self.mostrar_confirmar_cancelar = True
        else:
            self.reset_form()

    def cancelar_confirmacion(self):
        self.mostrar_confirmar_cancelar = False

    def actualizar(self):
        self.success_message = ""
        validacion = self._validar()
        if validacion is None:
            yield
            return
        monto_val, fecha_str = validacion

        self.loading = True
        yield

        try:
            with rx.session() as session:
                movimiento = session.get(Movimiento, self.editando_id)
                if not movimiento or movimiento.id_usuario != self.user_id:
                    self.error_monto = "Movimiento no encontrado"
                    self.loading = False
                    yield
                    return

                monto_original = movimiento.monto
                cat_id_original = movimiento.id_categoria

                cat_id = None
                if self.tipo == "gasto" and self.categoria_nombre:
                    cat = session.exec(
                        select(Categoria).where(Categoria.nombre == self.categoria_nombre)
                    ).first()
                    cat_id = cat.id if cat else None

                movimiento.tipo = self.tipo
                movimiento.monto = monto_val
                movimiento.id_categoria = cat_id if self.tipo == "gasto" else None
                movimiento.concepto = (
                    self.concepto.strip()
                    if self.tipo == "ingreso"
                    else (self.descripcion.strip() or None)
                )
                movimiento.fecha = fecha_str
                movimiento.es_recurrente = self.es_recurrente if self.tipo == "ingreso" else False

                if self.tipo == "ingreso" and self.es_recurrente:
                    if movimiento.id_recurrencia:
                        recurrencia = session.get(Recurrencia, movimiento.id_recurrencia)
                        if recurrencia:
                            recurrencia.concepto = self.concepto.strip()
                            recurrencia.monto = monto_val
                            recurrencia.fecha_inicio = fecha_str
                            recurrencia.activo = True
                            session.add(recurrencia)
                    else:
                        self._crear_recurrencia(session, movimiento, monto_val)
                else:
                    self._desactivar_recurrencia(session, movimiento)

                session.add(movimiento)
                session.commit()

                if self.tipo == "gasto":
                    self._verificar_presupuestos(session, monto_val, cat_id)
                    if cat_id_original != cat_id:
                        self._verificar_presupuestos(session, monto_original, cat_id_original)

            self._recalcular_totales()
            self._cargar_movimientos_recientes_sync()
            self.cargar_movimientos_filtrados()
            self.success_message = "Movimiento actualizado correctamente"
            self.cancelar_edicion()
            self.loading = False
            yield

        except Exception:
            self.loading = False
            self.error_monto = "Error de conexión. Verifica tu conexión e intenta de nuevo"
            yield

    @rx.event(stop_propagation=True)
    def pedir_eliminacion(self, mov_id: int):
        if not mov_id:
            return
        with rx.session() as session:
            m = session.get(Movimiento, mov_id)
            if not m or m.id_usuario != self.user_id:
                self.mostrar_confirmar_eliminar = False
                self.eliminar_actual = {}
                return
            cat_nombre = ""
            if m.id_categoria:
                cat = session.get(Categoria, m.id_categoria)
                cat_nombre = cat.nombre if cat else ""
            self.eliminar_actual = {
                "id": m.id,
                "tipo": m.tipo,
                "monto": m.monto,
                "concepto": m.concepto or "",
                "fecha": m.fecha,
                "categoria_nombre": cat_nombre,
                "es_recurrente": bool(m.es_recurrente),
            }
        self.mostrar_confirmar_eliminar = True

    def cancelar_eliminacion(self):
        self.mostrar_confirmar_eliminar = False
        self.eliminar_actual = {}

    def confirmar_eliminacion(self):
        self.loading = True
        yield
        try:
            with rx.session() as session:
                movimiento = session.get(Movimiento, self.eliminar_actual.get("id", 0))
                if not movimiento or movimiento.id_usuario != self.user_id:
                    self.error_monto = "Movimiento no encontrado"
                    self.loading = False
                    yield
                    return

                cat_id = movimiento.id_categoria
                es_gasto = movimiento.tipo == "gasto"
                session.delete(movimiento)
                session.commit()

                if es_gasto and cat_id:
                    self._verificar_presupuestos(session, 0, cat_id)

            self._recalcular_totales()
            self._cargar_movimientos_recientes_sync()
            self.cargar_movimientos_filtrados()
            self.mostrar_confirmar_eliminar = False
            self.eliminar_actual = {}
            self.mostrar_detalle = False
            self.loading = False
            self.success_message = "Movimiento eliminado correctamente"
            yield

        except Exception:
            self.loading = False
            self.error_monto = "Error de conexión. Verifica tu conexión e intenta de nuevo"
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


def generar_ingresos_recurrentes():
    try:
        hoy = date.today()
        with rx.session() as session:
            recurrencias = session.exec(
                select(Recurrencia).where(Recurrencia.activo == True)
            ).all()

            for rec in recurrencias:
                try:
                    inicio = datetime.fromisoformat(rec.fecha_inicio).date() if rec.fecha_inicio else None
                    fin = datetime.fromisoformat(rec.fecha_fin).date() if rec.fecha_fin else None
                except (ValueError, TypeError):
                    continue

                if fin and hoy > fin:
                    continue

                dia = rec.dia_mes if 1 <= rec.dia_mes <= 28 else 1

                if rec.ultima_generacion:
                    try:
                        ultima = datetime.fromisoformat(rec.ultima_generacion).date()
                    except (ValueError, TypeError):
                        ultima = None
                else:
                    ultima = None

                base = ultima or inicio or hoy

                def _siguiente_mes(f):
                    if f.month == 12:
                        return date(f.year + 1, 1, dia)
                    try:
                        return date(f.year, f.month + 1, dia)
                    except ValueError:
                        return date(f.year, f.month + 1, 1)

                cursor = _siguiente_mes(base)

                while cursor <= hoy:
                    movimiento = Movimiento(
                        id_usuario=rec.id_usuario,
                        tipo="ingreso",
                        monto=rec.monto,
                        concepto=rec.concepto,
                        fecha=cursor.strftime("%Y-%m-%d"),
                        es_recurrente=True,
                        id_recurrencia=rec.id,
                    )
                    session.add(movimiento)
                    rec.ultima_generacion = cursor.strftime("%Y-%m-%d")
                    session.add(rec)
                    cursor = _siguiente_mes(cursor)

            session.commit()
    except Exception:
        pass


async def tarea_ingresos_recurrentes():
    while True:
        generar_ingresos_recurrentes()
        await asyncio.sleep(RECURRENCIA_INTERVALO_SEG)
