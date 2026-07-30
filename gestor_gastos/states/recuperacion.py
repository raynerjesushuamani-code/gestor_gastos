import re
import time
import hashlib
import secrets
import reflex as rx
import bcrypt

from datetime import datetime, timedelta
from sqlmodel import select

from gestor_gastos.models.usuario import Usuario
from gestor_gastos.components.email import enviar_email_recuperacion


EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
PASSWORD_REGEX = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$")

TOKEN_EXPIRATION_HOURS = 1
COOLDOWN_SECONDS = 60


def generar_token() -> str:
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


class RecuperacionState(rx.State):
    email: str = ""
    error_email: str = ""
    error_general: str = ""
    success_message: str = ""
    loading: bool = False
    cooldown_until: float = 0.0

    token: str = ""
    new_password: str = ""
    confirm_password: str = ""
    error_new_password: str = ""
    error_confirm: str = ""
    token_valido: bool = False
    token_verificado: bool = False
    reset_loading: bool = False
    reset_success: bool = False

    @rx.var
    def is_cooldown(self) -> bool:
        if self.cooldown_until == 0:
            return False
        return time.time() < self.cooldown_until

    @rx.var
    def cooldown_seconds(self) -> int:
        if self.cooldown_until == 0:
            return 0
        remaining = int(self.cooldown_until - time.time())
        return max(0, remaining)

    @rx.var
    def fields_empty(self) -> bool:
        return not self.new_password or not self.confirm_password

    def set_email(self, value: str):
        self.email = value
        self.error_email = ""
        self.error_general = ""
        self.success_message = ""
        if value.strip() and not EMAIL_REGEX.match(value.strip()):
            self.error_email = "Ingresa un correo electrónico válido"

    def set_new_password(self, value: str):
        self.new_password = value
        self.error_new_password = ""
        if value and not PASSWORD_REGEX.match(value):
            self.error_new_password = (
                "Mínimo 8 caracteres, una mayúscula, una minúscula y un número"
            )

    def set_confirm_password(self, value: str):
        self.confirm_password = value
        self.error_confirm = ""
        if value and self.new_password != value:
            self.error_confirm = "Las contraseñas no coinciden"

    def handle_solicitar_recuperacion(self):
        self.error_email = ""
        self.error_general = ""
        self.success_message = ""

        if not self.email.strip():
            self.error_email = "El correo electrónico es obligatorio"
            yield
            return

        if not EMAIL_REGEX.match(self.email.strip()):
            self.error_email = "Ingresa un correo electrónico válido"
            yield
            return

        if self.is_cooldown:
            remaining = self.cooldown_seconds
            self.error_general = (
                f"Debes esperar {remaining} segundos antes de solicitar otro enlace"
            )
            yield
            return

        self.loading = True
        yield

        try:
            with rx.session() as session:
                user = session.exec(
                    select(Usuario).where(
                        Usuario.email == self.email.strip(),
                        Usuario.activo == True,
                    )
                ).first()

                if user is None:
                    self.success_message = (
                        "Si el correo está registrado, recibirás un enlace "
                        "para restablecer tu contraseña"
                    )
                    self.loading = False
                    self.cooldown_until = time.time() + COOLDOWN_SECONDS
                    yield
                    return

                token = generar_token()
                token_hashed = hash_token(token)
                expiracion = (
                    datetime.now() + timedelta(hours=TOKEN_EXPIRATION_HOURS)
                ).isoformat()

                user.token_recuperacion = token_hashed
                user.token_expiracion = expiracion
                session.add(user)
                session.commit()

                enviar_email_recuperacion(self.email.strip(), token)

                self.success_message = (
                    "Si el correo está registrado, recibirás un enlace "
                    "para restablecer tu contraseña"
                )
                self.loading = False
                self.cooldown_until = time.time() + COOLDOWN_SECONDS
                yield

        except Exception:
            self.error_general = (
                "Error de conexión. Verifica tu conexión e intenta de nuevo"
            )
            self.loading = False
            yield

    def verificar_token(self, token: str):
        if self.token_verificado:
            return

        self.token = token

        if not token:
            self.token_valido = False
            self.token_verificado = True
            return

        token_hashed = hash_token(token)

        try:
            with rx.session() as session:
                user = session.exec(
                    select(Usuario).where(
                        Usuario.token_recuperacion == token_hashed
                    )
                ).first()

                if user is None:
                    self.token_valido = False
                    self.token_verificado = True
                    return

                if user.token_expiracion is None:
                    self.token_valido = False
                    self.token_verificado = True
                    return

                expiracion = datetime.fromisoformat(user.token_expiracion)
                if datetime.now() > expiracion:
                    self.token_valido = False
                    self.token_verificado = True
                    return

                self.token_valido = True
                self.token_verificado = True

        except Exception:
            self.token_valido = False
            self.token_verificado = True

    def handle_restablecer_contrasena(self):
        self.error_new_password = ""
        self.error_confirm = ""
        self.error_general = ""

        if not self.new_password:
            self.error_new_password = "La contraseña es obligatoria"
            yield
            return

        if not PASSWORD_REGEX.match(self.new_password):
            self.error_new_password = (
                "Mínimo 8 caracteres, una mayúscula, una minúscula y un número"
            )
            yield
            return

        if not self.confirm_password:
            self.error_confirm = "Confirma tu contraseña"
            yield
            return

        if self.new_password != self.confirm_password:
            self.error_confirm = "Las contraseñas no coinciden"
            yield
            return

        token = self.token
        if not token:
            self.error_general = "Token inválido o no proporcionado"
            yield
            return

        token_hashed = hash_token(token)
        self.reset_loading = True
        yield

        try:
            with rx.session() as session:
                user = session.exec(
                    select(Usuario).where(
                        Usuario.token_recuperacion == token_hashed
                    )
                ).first()

                if user is None:
                    self.error_general = "Enlace inválido o ya utilizado"
                    self.reset_loading = False
                    yield
                    return

                if user.token_expiracion is None:
                    self.error_general = "Enlace inválido o ya utilizado"
                    self.reset_loading = False
                    yield
                    return

                expiracion = datetime.fromisoformat(user.token_expiracion)
                if datetime.now() > expiracion:
                    self.error_general = (
                        "El enlace ha expirado. Solicita uno nuevo"
                    )
                    self.reset_loading = False
                    yield
                    return

                password_bytes = self.new_password.encode("utf-8")
                salt = bcrypt.gensalt()
                password_hash = bcrypt.hashpw(password_bytes, salt).decode("utf-8")

                user.password_hash = password_hash
                user.token_recuperacion = None
                user.token_expiracion = None
                session.add(user)
                session.commit()

                self.reset_success = True
                self.reset_loading = False
                yield

        except Exception:
            self.error_general = (
                "Error de conexión. Verifica tu conexión e intenta de nuevo"
            )
            self.reset_loading = False
            yield

    def ir_al_login(self):
        return rx.redirect("/login")

    def ir_a_recuperar(self):
        return rx.redirect("/recuperar")
