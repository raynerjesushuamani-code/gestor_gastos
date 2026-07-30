import time
import reflex as rx
import bcrypt

from datetime import date
from sqlmodel import select

from gestor_gastos.models.usuario import Usuario
from gestor_gastos.models.movimiento import Movimiento


MAX_LOGIN_ATTEMPTS = 5
BLOCK_SECONDS = 300
SESSION_DURATION = 86400

MESES = [
    "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]


class LoginState(rx.State):
    email: str = ""
    password: str = ""
    error_email: str = ""
    error_password: str = ""
    error_general: str = ""
    success_message: str = ""
    loading: bool = False
    show_password: bool = False
    login_attempts: int = 0
    blocked_until: float = 0.0
    is_authenticated: bool = False
    user_email: str = ""
    user_id: int = 0
    show_logout_dialog: bool = False
    logout_message: str = ""
    session_start_time: float = 0.0

    total_ingresos: float = 0.0
    total_gastos: float = 0.0
    saldo: float = 0.0
    mes_actual: int = 0
    anio_actual: int = 0

    @rx.var
    def is_blocked(self) -> bool:
        if self.blocked_until == 0:
            return False
        if time.time() >= self.blocked_until:
            return False
        return True

    @rx.var
    def fields_empty(self) -> bool:
        return not self.email.strip() or not self.password

    @rx.var
    def mes_label(self) -> str:
        if self.mes_actual == 0 or self.anio_actual == 0:
            return date.today().strftime("%B %Y")
        return f"{MESES[self.mes_actual]} {self.anio_actual}"

    @rx.var
    def ingresos_formatted(self) -> str:
        return f"S/ {self.total_ingresos:,.2f}"

    @rx.var
    def gastos_formatted(self) -> str:
        return f"S/ {self.total_gastos:,.2f}"

    @rx.var
    def saldo_formatted(self) -> str:
        signo = "-" if self.saldo < 0 else ""
        return f"{signo}S/ {abs(self.saldo):,.2f}"

    def set_email(self, value: str):
        self.email = value
        self.error_email = ""
        self.logout_message = ""
        if not value.strip():
            self.error_email = "El correo electrónico es obligatorio"

    def set_password(self, value: str):
        self.password = value
        self.error_password = ""
        self.logout_message = ""
        if not value:
            self.error_password = "La contraseña es obligatoria"

    def toggle_show_password(self):
        self.show_password = not self.show_password

    def handle_login(self):
        self.error_general = ""
        self.error_email = ""
        self.error_password = ""
        self.success_message = ""
        self.logout_message = ""

        if self.blocked_until and time.time() >= self.blocked_until:
            self.blocked_until = 0
            self.login_attempts = 0

        if self.is_blocked:
            remaining = int(self.blocked_until - time.time())
            minutes = remaining // 60
            seconds = remaining % 60
            self.error_general = (
                f"Demasiados intentos. Espera {minutes}m {seconds}s "
                "antes de intentarlo nuevamente"
            )
            yield
            return

        if self.fields_empty:
            if not self.email.strip():
                self.error_email = "El correo electrónico es obligatorio"
            if not self.password:
                self.error_password = "La contraseña es obligatoria"
            yield
            return

        self.loading = True
        yield

        try:
            with rx.session() as session:
                user = session.exec(
                    select(Usuario).where(Usuario.email == self.email.strip())
                ).first()

                if user is None or not bcrypt.checkpw(
                    self.password.encode("utf-8"),
                    user.password_hash.encode("utf-8"),
                ):
                    self.login_attempts += 1

                    remaining = MAX_LOGIN_ATTEMPTS - self.login_attempts
                    if self.login_attempts >= MAX_LOGIN_ATTEMPTS:
                        self.blocked_until = time.time() + BLOCK_SECONDS
                        self.error_general = (
                            "Demasiados intentos. Espera 5 minutos "
                            "antes de intentarlo nuevamente"
                        )
                    else:
                        self.error_general = (
                            "Email o contraseña incorrectos. "
                            f"Por favor, inténtalo de nuevo. "
                            f"Intentos restantes: {remaining}"
                        )

                    self.loading = False
                    yield
                    return

                if not user.activo and user.fecha_baja is not None:
                    try:
                        from datetime import datetime
                        fecha = datetime.fromisoformat(user.fecha_baja)
                        if fecha <= datetime.now():
                            self.error_general = (
                                "Tu cuenta fue eliminada permanentemente. "
                                "Si deseas usar la aplicación nuevamente, crea una cuenta nueva."
                            )
                            self.loading = False
                            yield
                            return
                    except (ValueError, TypeError):
                        pass

                if user.fecha_baja is not None:
                    try:
                        from datetime import datetime
                        fecha = datetime.fromisoformat(user.fecha_baja)
                        if fecha > datetime.now():
                            user.activo = True
                            user.fecha_baja = None
                            session.commit()
                    except (ValueError, TypeError):
                        pass

                self.is_authenticated = True
                self.user_email = self.email
                self.user_id = user.id
                self.login_attempts = 0
                self.blocked_until = 0.0
                self.session_start_time = time.time()
                self.success_message = f"¡Bienvenido/a {self.email}!"
                self.loading = False
                self._load_financial_data()
                yield
                yield rx.redirect("/dashboard")

        except Exception:
            self.error_general = (
                "No hay conexión a internet. Conéctate para iniciar sesión"
            )
            self.loading = False
            yield

    def ir_al_registro(self):
        return rx.redirect("/registro")

    def ir_al_login(self):
        return rx.redirect("/login")

    def olvide_contrasena(self):
        return rx.redirect("/recuperar")

    def toggle_logout_dialog(self):
        self.show_logout_dialog = not self.show_logout_dialog

    def confirm_logout(self):
        self.is_authenticated = False
        self.user_email = ""
        self.user_id = 0
        self.email = ""
        self.password = ""
        self.show_logout_dialog = False
        self.session_start_time = 0.0
        self.error_email = ""
        self.error_password = ""
        self.error_general = ""
        self.success_message = ""
        self.login_attempts = 0
        self.blocked_until = 0.0
        self.total_ingresos = 0.0
        self.total_gastos = 0.0
        self.saldo = 0.0
        self.mes_actual = 0
        self.anio_actual = 0
        self.logout_message = "Sesión cerrada correctamente"
        yield
        yield rx.redirect("/login")

    def cancel_logout(self):
        self.show_logout_dialog = False

    def check_auth(self):
        if not self.is_authenticated:
            self._clear_all_data()
            self.logout_message = "Tu sesión ha expirado. Inicia sesión nuevamente"
            return rx.redirect("/login")
        if self.session_start_time and (time.time() - self.session_start_time) > SESSION_DURATION:
            self._clear_all_data()
            self.logout_message = "Tu sesión ha expirado. Inicia sesión nuevamente"
            return rx.redirect("/login")

    def handle_index(self):
        if self.is_authenticated:
            return rx.redirect("/dashboard")
        return rx.redirect("/login")

    def _load_financial_data(self):
        hoy = date.today()
        self.mes_actual = hoy.month
        self.anio_actual = hoy.year
        self._recalcular_totales()

    def _recalcular_totales(self):
        if not self.user_id:
            return
        try:
            with rx.session() as session:
                movimientos = session.exec(
                    select(Movimiento).where(
                        Movimiento.id_usuario == self.user_id
                    )
                ).all()
                ingresos = 0.0
                gastos = 0.0
                for m in movimientos:
                    try:
                        partes = m.fecha.split("-")
                        m_mes = int(partes[1])
                        m_anio = int(partes[0])
                    except (ValueError, IndexError):
                        continue
                    if m_mes == self.mes_actual and m_anio == self.anio_actual:
                        if m.tipo == "ingreso":
                            ingresos += m.monto
                        elif m.tipo == "gasto":
                            gastos += m.monto
                self.total_ingresos = round(ingresos, 2)
                self.total_gastos = round(gastos, 2)
                self.saldo = round(ingresos - gastos, 2)
        except Exception:
            self.total_ingresos = 0.0
            self.total_gastos = 0.0
            self.saldo = 0.0

    def _clear_all_data(self):
        self.is_authenticated = False
        self.user_email = ""
        self.user_id = 0
        self.session_start_time = 0.0
        self.total_ingresos = 0.0
        self.total_gastos = 0.0
        self.saldo = 0.0
        self.mes_actual = 0
        self.anio_actual = 0

    def mes_anterior(self):
        self.mes_actual -= 1
        if self.mes_actual < 1:
            self.mes_actual = 12
            self.anio_actual -= 1
        self._recalcular_totales()

    def mes_siguiente(self):
        self.mes_actual += 1
        if self.mes_actual > 12:
            self.mes_actual = 1
            self.anio_actual += 1
        self._recalcular_totales()
