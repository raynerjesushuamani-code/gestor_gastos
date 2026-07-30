import reflex as rx

from gestor_gastos.states.recuperacion import RecuperacionState
from gestor_gastos.components.styles import (
    COLOR_PRIMARY,
    COLOR_PRIMARY_HOVER,
    COLOR_ERROR,
    COLOR_SECONDARY,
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
):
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
            border_color=rx.cond(error != "", COLOR_ERROR, COLOR_BORDER),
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


def mensaje_error():
    return rx.cond(
        RecuperacionState.error_general != "",
        rx.box(
            rx.text(
                RecuperacionState.error_general,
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
        RecuperacionState.success_message != "",
        rx.box(
            rx.text(
                RecuperacionState.success_message,
                font_size="14px", color=COLOR_SECONDARY,
            ),
            bg=f"{COLOR_SECONDARY}10",
            border=f"1px solid {COLOR_SECONDARY}30",
            border_radius="10px",
            padding="12px 16px",
            mb="20px",
        ),
    )


def boton_enviar():
    return rx.cond(
        RecuperacionState.loading,
        rx.button(
            rx.spinner(color="white", thickness=2),
            "  Enviando...",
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
            aria_label="Enviando enlace, espere por favor",
        ),
        rx.cond(
            RecuperacionState.is_cooldown,
            rx.button(
                rx.text(
                    "Reenviar en ",
                    RecuperacionState.cooldown_seconds,
                    "s",
                ),
                width="100%",
                height="48px",
                font_size="16px",
                font_weight="600",
                border_radius="10px",
                bg=COLOR_BORDER,
                color=COLOR_TEXT_MUTED,
                cursor="not-allowed",
                disabled=True,
                aria_label="Botón de cooldown",
            ),
            rx.button(
                "Enviar enlace",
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
                on_click=RecuperacionState.handle_solicitar_recuperacion,
                aria_label="Enviar enlace de recuperación",
            ),
        ),
    )


def recuperar() -> rx.Component:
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
                        "Recuperar contraseña",
                        font_size="22px",
                        font_weight="700",
                        color=COLOR_TEXT,
                        text_align="center",
                        mb="4px",
                    ),
                    rx.text(
                        "Ingresa tu correo y te enviaremos un enlace para restablecer tu contraseña",
                        font_size="14px",
                        color=COLOR_TEXT_MUTED,
                        text_align="center",
                        mb="24px",
                    ),
                    mensaje_error(),
                    mensaje_exito(),
                    input_field(
                        label="Correo electrónico",
                        value=RecuperacionState.email,
                        on_change=RecuperacionState.set_email,
                        type="email",
                        placeholder="tu@correo.com",
                        error=RecuperacionState.error_email,
                    ),
                    boton_enviar(),
                    rx.text(
                        "Volver al inicio de sesión",
                        on_click=RecuperacionState.ir_al_login,
                        color=COLOR_PRIMARY,
                        font_size="14px",
                        font_weight="600",
                        text_align="center",
                        cursor="pointer",
                        mt="16px",
                        _hover={"opacity": 0.8},
                        aria_label="Volver al inicio de sesión",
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
