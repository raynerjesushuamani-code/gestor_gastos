import re
import reflex as rx
import bcrypt

from sqlmodel import select

from gestor_gastos.models.usuario import Usuario


EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
PASSWORD_REGEX = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$")


class RegistroState(rx.State):
    email: str = ""
    password: str = ""
    confirm_password: str = ""
    error_email: str = ""
    error_password: str = ""
    error_confirm: str = ""
    error_general: str = ""
    success_message: str = ""
    loading: bool = False

    def set_email(self, value: str):
        self.email = value
        self.error_email = ""
        if value.strip() and not EMAIL_REGEX.match(value.strip()):
            self.error_email = "Ingresa un correo electrónico válido"

    def set_password(self, value: str):
        self.password = value
        self.error_password = ""
        if value and not PASSWORD_REGEX.match(value):
            self.error_password = (
                "Mínimo 8 caracteres, una mayúscula, una minúscula y un número"
            )

    def set_confirm_password(self, value: str):
        self.confirm_password = value
        self.error_confirm = ""
        if value and self.password != value:
            self.error_confirm = "Las contraseñas no coinciden"

    def validate_email(self):
        if not self.email.strip():
            self.error_email = "El correo electrónico es obligatorio"
            return False
        if not EMAIL_REGEX.match(self.email.strip()):
            self.error_email = "Ingresa un correo electrónico válido"
            return False
        self.error_email = ""
        return True

    def validate_password(self):
        if not self.password:
            self.error_password = "La contraseña es obligatoria"
            return False
        if not PASSWORD_REGEX.match(self.password):
            self.error_password = (
                "Mínimo 8 caracteres, una mayúscula, una minúscula y un número"
            )
            return False
        self.error_password = ""
        return True

    def validate_confirm_password(self):
        if not self.confirm_password:
            self.error_confirm = "Confirma tu contraseña"
            return False
        if self.password != self.confirm_password:
            self.error_confirm = "Las contraseñas no coinciden"
            return False
        self.error_confirm = ""
        return True

    def validate_all(self):
        valid = True
        valid &= self.validate_email()
        valid &= self.validate_password()
        valid &= self.validate_confirm_password()
        return valid

    def handle_register(self):
        self.error_general = ""
        self.success_message = ""

        if not self.validate_all():
            yield
            return

        self.loading = True
        yield

        try:
            with rx.session() as session:
                existing = session.exec(
                    select(Usuario).where(Usuario.email == self.email.strip())
                ).first()
                if existing is not None:
                    self.error_general = (
                        "Este correo ya está registrado. ¿Ya tienes cuenta? Inicia sesión"
                    )
                    self.loading = False
                    yield
                    return

            password_bytes = self.password.encode("utf-8")
            salt = bcrypt.gensalt()
            password_hash = bcrypt.hashpw(password_bytes, salt).decode("utf-8")

            nuevo_usuario = Usuario(
                email=self.email.strip(),
                password_hash=password_hash,
            )
            with rx.session() as session:
                session.add(nuevo_usuario)
                session.commit()

            self.success_message = "Cuenta creada correctamente. Redirigiendo al inicio de sesión..."
            self.loading = False
            yield
            yield rx.redirect("/login")
        except Exception:
            self.error_general = (
                "Error de conexión: no se pudo completar el registro. "
                "Por favor, verifica tu conexión e intenta de nuevo."
            )
            self.loading = False
            yield

    def ir_al_login(self):
        return rx.redirect("/login")

    def reintentar(self):
        self.error_general = ""
        self.loading = False
