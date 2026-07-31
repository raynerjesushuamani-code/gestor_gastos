import reflex as rx
import bcrypt

from datetime import datetime, timedelta
from sqlmodel import select

from gestor_gastos.models.usuario import Usuario
from gestor_gastos.components.email import enviar_email_eliminacion
from gestor_gastos.states.login import LoginState


GRACE_DAYS = 30


class AjustesState(LoginState):
    delete_show_warning: bool = False
    delete_password: str = ""
    delete_error: str = ""
    delete_loading: bool = False
    delete_success: str = ""
    delete_cancel_message: str = ""

    show_delete_dialog: bool = False

    gracia_activa: bool = False
    gracia_fecha: str = ""

    def ir_a_ajustes(self):
        return rx.redirect("/ajustes")

    def show_warning(self):
        self.delete_show_warning = True
        self.delete_password = ""
        self.delete_error = ""
        self.delete_success = ""
        self.show_delete_dialog = True

    def hide_delete_dialog(self):
        self.show_delete_dialog = False
        self.delete_show_warning = False
        self.delete_password = ""
        self.delete_error = ""

    def set_delete_password(self, value: str):
        self.delete_password = value
        self.delete_error = ""

    def confirm_deletion(self):
        if not self.delete_password:
            self.delete_error = "Ingresa tu contraseña para confirmar"
            yield
            return

        if not self.user_id:
            self.delete_error = "Debes iniciar sesión"
            yield
            return

        self.delete_loading = True
        yield

        try:
            with rx.session() as session:
                user = session.exec(
                    select(Usuario).where(Usuario.id == self.user_id)
                ).first()

                if user is None:
                    self.delete_error = "Usuario no encontrado"
                    self.delete_loading = False
                    yield
                    return

                if not bcrypt.checkpw(
                    self.delete_password.encode("utf-8"),
                    user.password_hash.encode("utf-8"),
                ):
                    self.delete_error = "Contraseña incorrecta"
                    self.delete_loading = False
                    yield
                    return

                fecha_baja = (datetime.now() + timedelta(days=GRACE_DAYS)).isoformat()
                user.activo = False
                user.fecha_baja = fecha_baja
                session.add(user)
                session.commit()

            enviar_email_eliminacion(self.user_email, fecha_baja)

            self.logout_message = (
                f"Tu cuenta se eliminará en {GRACE_DAYS} días. "
                "Recibirás un correo de confirmación. "
                "Si inicias sesión dentro de este período, la eliminación se cancelará automáticamente."
            )
            self.delete_loading = False
            self.show_delete_dialog = False
            yield
            yield rx.redirect("/login")

        except Exception:
            self.delete_error = (
                "Error de conexión. Verifica tu conexión e intenta de nuevo"
            )
            self.delete_loading = False
            yield

    def cancelar_eliminacion(self):
        if not self.user_id:
            return

        try:
            with rx.session() as session:
                user = session.exec(
                    select(Usuario).where(Usuario.id == self.user_id)
                ).first()

                if user is None:
                    return

                if user.fecha_baja is None:
                    return

                user.activo = True
                user.fecha_baja = None
                session.add(user)
                session.commit()

            self.gracia_activa = False
            self.gracia_fecha = ""
            self.delete_cancel_message = (
                "La eliminación de tu cuenta ha sido cancelada. "
                "Puedes seguir usando la aplicación con normalidad."
            )

        except Exception:
            pass

    def ir_al_dashboard(self):
        return rx.redirect("/dashboard")
