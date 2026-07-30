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


def password_field(
    label: str,
    value: rx.Var,
    on_change,
    placeholder: str = "",
    error: rx.Var = "",
):
    return rx.box(
        rx.text(label, font_size="14px", font_weight="500", mb="6px", color=COLOR_TEXT),
        rx.input(
            value=value,
            on_change=on_change,
            type="password",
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


def boton_guardar():
    return rx.cond(
        RecuperacionState.reset_loading,
        rx.button(
            rx.spinner(color="white", thickness=2),
            "  Guardando...",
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
            aria_label="Guardando nueva contraseña",
        ),
        rx.button(
            "Guardar nueva contraseña",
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
            on_click=RecuperacionState.handle_restablecer_contrasena,
            aria_label="Guardar nueva contraseña",
        ),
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


def formulario_restablecer():
    return rx.vstack(
        rx.text(
            "Nueva contraseña",
            font_size="22px",
            font_weight="700",
            color=COLOR_TEXT,
            text_align="center",
            mb="4px",
        ),
        rx.text(
            "Crea una nueva contraseña para tu cuenta",
            font_size="14px",
            color=COLOR_TEXT_MUTED,
            text_align="center",
            mb="24px",
        ),
        mensaje_error(),
        password_field(
            label="Nueva contraseña",
            value=RecuperacionState.new_password,
            on_change=RecuperacionState.set_new_password,
            placeholder="••••••••",
            error=RecuperacionState.error_new_password,
        ),
        password_field(
            label="Confirmar contraseña",
            value=RecuperacionState.confirm_password,
            on_change=RecuperacionState.set_confirm_password,
            placeholder="••••••••",
            error=RecuperacionState.error_confirm,
        ),
        boton_guardar(),
        spacing="0",
        width="100%",
    )


def exito_restablecido():
    return rx.vstack(
        rx.text("\u2713", font_size="48px", color=COLOR_SECONDARY),
        rx.text(
            "Contraseña actualizada",
            font_size="22px",
            font_weight="700",
            color=COLOR_TEXT,
            text_align="center",
        ),
        rx.text(
            "Tu contraseña ha sido restablecida correctamente. Ya puedes iniciar sesión con tu nueva contraseña.",
            font_size="14px",
            color=COLOR_TEXT_MUTED,
            text_align="center",
        ),
        rx.button(
            "Iniciar sesión",
            on_click=RecuperacionState.ir_al_login,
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
            mt="8px",
            aria_label="Ir a iniciar sesión",
        ),
        spacing="3",
        width="100%",
        align="center",
    )


def token_invalido():
    return rx.vstack(
        rx.text("\u274C", font_size="48px"),
        rx.text(
            "Enlace inválido o expirado",
            font_size="22px",
            font_weight="700",
            color=COLOR_TEXT,
            text_align="center",
        ),
        rx.text(
            "El enlace de recuperación no es válido o ha expirado. Solicita uno nuevo.",
            font_size="14px",
            color=COLOR_TEXT_MUTED,
            text_align="center",
        ),
        rx.button(
            "Solicitar nuevo enlace",
            on_click=RecuperacionState.ir_a_recuperar,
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
            mt="8px",
            aria_label="Solicitar nuevo enlace de recuperación",
        ),
        spacing="3",
        width="100%",
        align="center",
    )


def restablecer() -> rx.Component:
    token = rx.State.router.url.query_parameters.get("token", "")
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
                    rx.cond(
                        RecuperacionState.reset_success,
                        exito_restablecido(),
                        rx.cond(
                            ~RecuperacionState.token_verificado,
                            rx.center(
                                rx.spinner(color=COLOR_PRIMARY, thickness=3),
                                width="100%",
                                height="200px",
                            ),
                            rx.cond(
                                RecuperacionState.token_valido,
                                formulario_restablecer(),
                                token_invalido(),
                            ),
                        ),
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
        on_mount=RecuperacionState.verificar_token(token),
    )
