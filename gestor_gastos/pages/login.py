import reflex as rx

from gestor_gastos.states.login import LoginState
from gestor_gastos.components.styles import (
    COLOR_PRIMARY,
    COLOR_PRIMARY_HOVER,
    COLOR_ERROR,
    COLOR_BG,
    COLOR_TEXT,
    COLOR_TEXT_MUTED,
    COLOR_BORDER,
    COLOR_INPUT_BG,
    card_container,
)


def input_field(
    label: str,
    value: rx.Var,
    on_change,
    type: str = "text",
    placeholder: str = "",
    error: rx.Var = "",
    show_empty_error: bool = False,
):
    has_error = rx.cond(
        error != "",
        True,
        rx.cond(show_empty_error & (value == ""), True, False),
    )
    return rx.box(
        rx.text(label, font_size="14px", font_weight="500", mb="6px", color=COLOR_TEXT),
        rx.input(
            value=value,
            on_change=on_change,
            type=type,
            placeholder=placeholder,
            width="100%",
            height="48px",
            font_size="16px",
            padding="0 16px",
            border=f"1.5px solid {COLOR_BORDER}",
            border_color=rx.cond(has_error, COLOR_ERROR, COLOR_BORDER),
            border_radius="10px",
            bg=COLOR_INPUT_BG,
            color=COLOR_TEXT,
            outline="none",
            _focus={
                "border_color": COLOR_PRIMARY,
                "box_shadow": f"0 0 0 3px {COLOR_PRIMARY}20",
            },
            aria_label=label,
        ),
        rx.cond(
            error != "",
            rx.text(error, font_size="13px", color=COLOR_ERROR, mt="4px"),
        ),
        mb="20px",
        width="100%",
    )


def mensaje_error_general():
    return rx.cond(
        LoginState.error_general != "",
        rx.box(
            rx.text(
                LoginState.error_general,
                font_size="14px", color=COLOR_ERROR,
            ),
            bg=f"{COLOR_ERROR}10",
            border=f"1px solid {COLOR_ERROR}30",
            border_radius="10px",
            padding="12px 16px",
            mb="20px",
        ),
    )


def mensaje_exito():
    return rx.cond(
        LoginState.success_message != "",
        rx.box(
            rx.text(
                LoginState.success_message,
                font_size="14px", color="white",
            ),
            bg=COLOR_PRIMARY,
            border_radius="10px",
            padding="12px 16px",
            mb="20px",
        ),
        rx.cond(
            LoginState.logout_message != "",
            rx.box(
                rx.text(
                    LoginState.logout_message,
                    font_size="14px", color="white",
                ),
                bg=COLOR_PRIMARY,
                border_radius="10px",
                padding="12px 16px",
                mb="20px",
            ),
        ),
    )


def password_field():
    has_error = rx.cond(
        LoginState.error_password != "",
        True,
        rx.cond(LoginState.password == "", True, False),
    )
    return rx.box(
        rx.text("Contraseña", font_size="14px", font_weight="500", mb="6px", color=COLOR_TEXT),
        rx.input(
            value=LoginState.password,
            on_change=LoginState.set_password,
            type=rx.cond(LoginState.show_password, "text", "password"),
            placeholder="\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022",
            width="100%",
            height="48px",
            font_size="16px",
            padding="0 48px 0 16px",
            border=f"1.5px solid {COLOR_BORDER}",
            border_color=rx.cond(has_error, COLOR_ERROR, COLOR_BORDER),
            border_radius="10px",
            bg=COLOR_INPUT_BG,
            color=COLOR_TEXT,
            outline="none",
            _focus={
                "border_color": COLOR_PRIMARY,
                "box_shadow": f"0 0 0 3px {COLOR_PRIMARY}20",
            },
            aria_label="Contraseña",
        ),
        rx.text(
            rx.cond(LoginState.show_password, "Ocultar", "Mostrar"),
            on_click=LoginState.toggle_show_password,
            color=COLOR_PRIMARY,
            font_size="13px",
            font_weight="600",
            cursor="pointer",
            position="absolute",
            right="16px",
            top="38px",
            _hover={"opacity": 0.8},
            aria_label="Mostrar u ocultar contraseña",
        ),
        position="relative",
        mb="20px",
        width="100%",
    )


def boton_login():
    return rx.cond(
        LoginState.loading,
        rx.button(
            rx.spinner(color="white", thickness=2),
            "  Verificando...",
            width="100%",
            height="48px",
            font_size="16px",
            font_weight="600",
            border_radius="10px",
            bg=COLOR_PRIMARY,
            color="white",
            opacity=0.7,
            cursor="not-allowed",
            disabled=True,
            aria_label="Verificando credenciales",
        ),
        rx.cond(
            LoginState.is_blocked,
            rx.button(
                "Intentar más tarde",
                width="100%",
                height="48px",
                font_size="16px",
                font_weight="600",
                border_radius="10px",
                bg=COLOR_BORDER,
                color=COLOR_TEXT_MUTED,
                cursor="not-allowed",
                disabled=True,
                aria_label="Botón bloqueado por intentos fallidos",
            ),
            rx.cond(
                LoginState.fields_empty,
                rx.button(
                    "Iniciar sesión",
                    width="100%",
                    height="48px",
                    font_size="16px",
                    font_weight="600",
                    border_radius="10px",
                    bg=COLOR_BORDER,
                    color=COLOR_TEXT_MUTED,
                    cursor="not-allowed",
                    disabled=True,
                    aria_label="Iniciar sesión",
                ),
                rx.button(
                    "Iniciar sesión",
                    width="100%",
                    height="48px",
                    font_size="16px",
                    font_weight="600",
                    border_radius="10px",
                    bg=COLOR_PRIMARY,
                    color="white",
                    border="none",
                    cursor="pointer",
                    _hover={"bg": COLOR_PRIMARY_HOVER},
                    on_click=LoginState.handle_login,
                    aria_label="Iniciar sesión",
                ),
            ),
        ),
    )


def login() -> rx.Component:
    return rx.box(
        rx.center(
            rx.vstack(
                rx.text(
                    "Gestor de Gastos",
                    font_size="24px",
                    font_weight="700",
                    color=COLOR_PRIMARY,
                    text_align="center",
                ),
                card_container(
                    rx.text(
                        "Iniciar sesión",
                        font_size="22px",
                        font_weight="700",
                        color=COLOR_TEXT,
                        text_align="center",
                        mb="4px",
                    ),
                    rx.text(
                        "Accede a tu panel de control",
                        font_size="14px",
                        color=COLOR_TEXT_MUTED,
                        text_align="center",
                        mb="24px",
                    ),
                    mensaje_error_general(),
                    mensaje_exito(),
                    input_field(
                        label="Correo electrónico",
                        value=LoginState.email,
                        on_change=LoginState.set_email,
                        type="email",
                        placeholder="tu@correo.com",
                        error=LoginState.error_email,
                        show_empty_error=True,
                    ),
                    password_field(),
                    boton_login(),
                    rx.text(
                        "¿Olvidaste tu contraseña?",
                        on_click=LoginState.olvide_contrasena,
                        color=COLOR_PRIMARY,
                        font_size="14px",
                        font_weight="500",
                        text_align="center",
                        cursor="pointer",
                        mt="12px",
                        _hover={"opacity": 0.8},
                        aria_label="Recuperar contraseña",
                    ),
                    rx.flex(
                        rx.text("¿No tienes cuenta? ", font_size="14px", color=COLOR_TEXT_MUTED),
                        rx.text(
                            "Registrarse",
                            on_click=LoginState.ir_al_registro,
                            color=COLOR_PRIMARY,
                            font_size="14px",
                            font_weight="600",
                            text_decoration="underline",
                            cursor="pointer",
                            aria_label="Ir a registro",
                        ),
                        direction="row",
                        justify="center",
                        mt="20px",
                        gap="4px",
                    ),
                ),
                align="center",
                width="100%",
                max_width="440px",
            ),
            width="100%",
            min_height="100vh",
            bg=COLOR_BG,
            padding="20px",
        ),
        width="100%",
    )
