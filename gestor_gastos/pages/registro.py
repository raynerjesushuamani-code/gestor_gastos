import reflex as rx

from gestor_gastos.states.registro import RegistroState
from gestor_gastos.components.styles import (
    COLOR_PRIMARY,
    COLOR_PRIMARY_HOVER,
    COLOR_ERROR,
    COLOR_BG,
    COLOR_TEXT,
    COLOR_TEXT_MUTED,
    COLOR_SECONDARY,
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


def mensaje_error_general():
    return rx.cond(
        RegistroState.error_general != "",
        rx.box(
            rx.flex(
                rx.text("!", font_size="16px", color=COLOR_ERROR, font_weight="700"),
                rx.text(RegistroState.error_general, font_size="14px", color=COLOR_ERROR),
                rx.cond(
                    RegistroState.error_general.contains("ya está registrado"),
                    rx.text(
                        "Iniciar sesión",
                        on_click=RegistroState.ir_al_login,
                        color=COLOR_PRIMARY,
                        font_size="14px",
                        font_weight="600",
                        text_decoration="underline",
                        cursor="pointer",
                    ),
                ),
                rx.cond(
                    RegistroState.error_general.contains("Error de conexión"),
                    rx.text(
                        "Reintentar",
                        on_click=RegistroState.reintentar,
                        color=COLOR_PRIMARY,
                        font_size="14px",
                        font_weight="600",
                        text_decoration="underline",
                        cursor="pointer",
                    ),
                ),
                direction="row",
                align="center",
                gap="2",
                wrap="wrap",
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
        RegistroState.success_message != "",
        rx.box(
            rx.flex(
                rx.text("\u2713", font_size="16px", color=COLOR_SECONDARY, font_weight="700"),
                rx.text(RegistroState.success_message, font_size="14px", color=COLOR_SECONDARY),
                direction="row",
                align="center",
                gap="2",
            ),
            bg=f"{COLOR_SECONDARY}10",
            border=f"1px solid {COLOR_SECONDARY}30",
            border_radius="10px",
            padding="12px 16px",
            mb="20px",
        ),
    )


def boton_register():
    return rx.cond(
        RegistroState.loading,
        rx.button(
            rx.spinner(color="white", thickness=2),
            "  Registrando...",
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
            aria_label="Registrando, espere por favor",
        ),
        rx.button(
            "Registrarse",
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
            on_click=RegistroState.handle_register,
            aria_label="Registrarse",
        ),
    )


def registro() -> rx.Component:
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
                        "Crear cuenta",
                        font_size="22px",
                        font_weight="700",
                        color=COLOR_TEXT,
                        text_align="center",
                        mb="4px",
                    ),
                    rx.text(
                        "Ingresa tus datos para registrarte",
                        font_size="14px",
                        color=COLOR_TEXT_MUTED,
                        text_align="center",
                        mb="24px",
                    ),
                    mensaje_error_general(),
                    mensaje_exito(),
                    input_field(
                        label="Correo electrónico",
                        value=RegistroState.email,
                        on_change=RegistroState.set_email,
                        type="email",
                        placeholder="tu@correo.com",
                        error=RegistroState.error_email,
                    ),
                    input_field(
                        label="Contraseña",
                        value=RegistroState.password,
                        on_change=RegistroState.set_password,
                        type="password",
                        placeholder="\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022",
                        error=RegistroState.error_password,
                    ),
                    input_field(
                        label="Confirmar contraseña",
                        value=RegistroState.confirm_password,
                        on_change=RegistroState.set_confirm_password,
                        type="password",
                        placeholder="\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022",
                        error=RegistroState.error_confirm,
                    ),
                    boton_register(),
                    rx.flex(
                        rx.text("¿Ya tienes cuenta? ", font_size="14px", color=COLOR_TEXT_MUTED),
                        rx.text(
                            "Inicia sesión",
                            on_click=RegistroState.ir_al_login,
                            color=COLOR_PRIMARY,
                            font_size="14px",
                            font_weight="600",
                            text_decoration="underline",
                            cursor="pointer",
                            aria_label="Ir a inicio de sesión",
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
