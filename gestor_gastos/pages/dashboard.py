import reflex as rx

from gestor_gastos.states.login import LoginState
from gestor_gastos.states.ajustes import AjustesState
from gestor_gastos.states.movimientos import MovimientoState
from gestor_gastos.states.categorias import CategoriasState
from gestor_gastos.components.styles import (
    COLOR_PRIMARY,
    COLOR_PRIMARY_HOVER,
    COLOR_ERROR,
    COLOR_BG,
    COLOR_TEXT,
    COLOR_TEXT_MUTED,
    COLOR_CARD,
    COLOR_BORDER,
    COLOR_SECONDARY,
)

MESES = [
    "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]


SIDEBAR_WIDTH = "260px"


def sidebar_item(icon: str, text: str, active: bool = False):
    return rx.flex(
        rx.text(icon, font_size="20px"),
        rx.text(text, font_size="14px", font_weight=rx.cond(active, "600", "400")),
        direction="row",
        align="center",
        gap="3",
        padding="12px 20px",
        border_radius="10px",
        bg=rx.cond(active, f"{COLOR_PRIMARY}10", "transparent"),
        color=rx.cond(active, COLOR_PRIMARY, COLOR_TEXT),
        cursor="pointer",
        _hover={"bg": f"{COLOR_PRIMARY}08"},
        width="100%",
    )


def sidebar():
    return rx.box(
        rx.vstack(
            rx.text(
                "Gestor de Gastos",
                font_size="18px",
                font_weight="700",
                color=COLOR_PRIMARY,
                padding="20px",
            ),
            rx.box(
                rx.text("Menú", font_size="11px", font_weight="600", color=COLOR_TEXT_MUTED, text_transform="uppercase", letter_spacing="1px", mb="8px"),
                sidebar_item("\U0001f4ca", "Resumen", active=True),
                rx.flex(
                    rx.text("\U0001f4b8", font_size="20px"),
                    rx.text("Movimientos", font_size="14px"),
                    direction="row", align="center", gap="3",
                    padding="12px 20px", border_radius="10px",
                    cursor="pointer",
                    _hover={"bg": f"{COLOR_PRIMARY}08"},
                    on_click=MovimientoState.ir_a_movimientos,
                    width="100%",
                ),
                sidebar_item("\U0001f4b0", "Presupuestos"),
                rx.flex(
                    rx.text("\U0001f4cb", font_size="20px"),
                    rx.text("Categorías", font_size="14px"),
                    direction="row", align="center", gap="3",
                    padding="12px 20px", border_radius="10px",
                    cursor="pointer",
                    _hover={"bg": f"{COLOR_PRIMARY}08"},
                    on_click=CategoriasState.ir_a_categorias,
                    width="100%",
                ),
                width="100%",
                padding="0 12px",
            ),
            rx.spacer(),
                rx.box(
                    rx.text("Cuenta", font_size="11px", font_weight="600", color=COLOR_TEXT_MUTED, text_transform="uppercase", letter_spacing="1px", mb="8px"),
                    rx.flex(
                        rx.text("\u2699\ufe0f", font_size="20px"),
                        rx.text("Ajustes", font_size="14px"),
                        direction="row", align="center", gap="3",
                        padding="12px 20px", border_radius="10px",
                        cursor="pointer",
                        _hover={"bg": f"{COLOR_PRIMARY}08"},
                        on_click=AjustesState.ir_a_ajustes,
                        width="100%",
                    ),
                rx.flex(
                    rx.text("\U0001f6aa", font_size="20px"),
                    rx.text("Cerrar sesión", font_size="14px"),
                    direction="row",
                    align="center",
                    gap="3",
                    padding="12px 20px",
                    border_radius="10px",
                    color=COLOR_ERROR,
                    cursor="pointer",
                    _hover={"bg": f"{COLOR_ERROR}08"},
                    on_click=LoginState.toggle_logout_dialog,
                    width="100%",
                ),
                width="100%",
                padding="0 12px",
            ),
            spacing="0",
            height="100%",
            align="stretch",
        ),
        width=SIDEBAR_WIDTH,
        height="100vh",
        bg=COLOR_CARD,
        border_right=f"1px solid {COLOR_BORDER}",
        position="fixed",
        left="0",
        top="0",
    )


def logout_dialog():
    return rx.cond(
        LoginState.show_logout_dialog,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.text("\U0001f6aa", font_size="40px"),
                    rx.text("Cerrar sesión", font_size="20px", font_weight="700", color=COLOR_TEXT),
                    rx.text("¿Estás seguro de que quieres cerrar sesión?", font_size="14px", color=COLOR_TEXT_MUTED, text_align="center"),
                    rx.flex(
                        rx.button(
                            "Cancelar",
                            on_click=LoginState.cancel_logout,
                            width="50%", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                            border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                            _hover={"bg": COLOR_BORDER}, aria_label="Cancelar cierre de sesión",
                        ),
                        rx.button(
                            "Cerrar sesión",
                            on_click=LoginState.confirm_logout,
                            width="50%", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_ERROR, color="white",
                            border="none", cursor="pointer",
                            _hover={"opacity": 0.9}, aria_label="Confirmar cierre de sesión",
                        ),
                        gap="3", width="100%", mt="8px",
                    ),
                    spacing="3", width="100%", align="center",
                ),
                bg=COLOR_CARD, border_radius="16px", padding="32px",
                width="100%", max_width="380px", box_shadow="0 20px 60px rgba(0,0,0,0.15)",
            ),
            position="fixed", top="0", left="0", width="100vw", height="100vh",
            bg="rgba(0,0,0,0.4)", display="flex", align_items="center",
            justify_content="center", z_index="1000",
        ),
    )


def logout_toast():
    return rx.cond(
        LoginState.logout_message != "",
        rx.box(
            rx.flex(
                rx.text("\u2713", font_size="16px", color="white", font_weight="700"),
                rx.text(LoginState.logout_message, font_size="14px", color="white"),
                direction="row", align="center", gap="2",
            ),
            bg=COLOR_PRIMARY, border_radius="10px", padding="12px 20px",
            position="fixed", top="20px", right="20px", z_index="2000",
            box_shadow="0 4px 20px rgba(0,0,0,0.15)",
        ),
    )


def dashboard_content():
    return rx.box(
        sidebar(),
        logout_dialog(),
        logout_toast(),
        rx.box(
            rx.vstack(
                rx.flex(
                    rx.box(
                        rx.text("Resumen", font_size="24px", font_weight="700", color=COLOR_TEXT),
                        rx.text(f"Bienvenido/a, {LoginState.user_email}", font_size="14px", color=COLOR_TEXT_MUTED),
                    ),
                    justify="between", align="center", width="100%",
                ),
                rx.flex(
                    rx.button(
                        "\u25C0",
                        on_click=LoginState.mes_anterior,
                        width="36px", height="36px", font_size="14px",
                        border_radius="8px", bg=COLOR_CARD, color=COLOR_TEXT,
                        border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                        _hover={"bg": COLOR_BORDER},
                        aria_label="Mes anterior",
                    ),
                    rx.text(
                        LoginState.mes_label,
                        font_size="16px", font_weight="600", color=COLOR_TEXT,
                        min_width="160px", text_align="center",
                    ),
                    rx.button(
                        "\u25B6",
                        on_click=LoginState.mes_siguiente,
                        width="36px", height="36px", font_size="14px",
                        border_radius="8px", bg=COLOR_CARD, color=COLOR_TEXT,
                        border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                        _hover={"bg": COLOR_BORDER},
                        aria_label="Mes siguiente",
                    ),
                    justify="center", align="center", gap="3", width="100%",
                ),
                rx.grid(
                    rx.box(
                        rx.text("Ingresos", font_size="13px", color=COLOR_TEXT_MUTED, mb="4px"),
                        rx.text(
                            LoginState.ingresos_formatted,
                            font_size="28px", font_weight="700", color=COLOR_SECONDARY,
                        ),
                        bg=COLOR_CARD, border_radius="12px", padding="20px",
                        box_shadow="0 1px 4px rgba(0,0,0,0.04)",
                    ),
                    rx.box(
                        rx.text("Gastos", font_size="13px", color=COLOR_TEXT_MUTED, mb="4px"),
                        rx.text(
                            LoginState.gastos_formatted,
                            font_size="28px", font_weight="700", color=COLOR_ERROR,
                        ),
                        bg=COLOR_CARD, border_radius="12px", padding="20px",
                        box_shadow="0 1px 4px rgba(0,0,0,0.04)",
                    ),
                    rx.box(
                        rx.text("Saldo", font_size="13px", color=COLOR_TEXT_MUTED, mb="4px"),
                        rx.text(
                            LoginState.saldo_formatted,
                            font_size="28px", font_weight="700",
                            color=rx.cond(LoginState.saldo >= 0, COLOR_SECONDARY, COLOR_ERROR),
                        ),
                        bg=COLOR_CARD, border_radius="12px", padding="20px",
                        box_shadow="0 1px 4px rgba(0,0,0,0.04)",
                    ),
                    columns="3", spacing="4", width="100%",
                ),
                spacing="6", width="100%",
            ),
            margin_left=SIDEBAR_WIDTH, padding="32px",
            min_height="100vh", bg=COLOR_BG,
        ),
        width="100%",
    )


def denied_access():
    return rx.center(
        rx.vstack(
            rx.text("\U0001f512", font_size="48px"),
            rx.text("Acceso denegado", font_size="24px", font_weight="700", color=COLOR_TEXT),
            rx.text("Debes iniciar sesión para acceder a esta página", font_size="14px", color=COLOR_TEXT_MUTED, text_align="center"),
            rx.button(
                "Iniciar sesión",
                on_click=LoginState.ir_al_login,
                width="200px", height="44px", font_size="14px", font_weight="600",
                border_radius="10px", bg=COLOR_PRIMARY, color="white",
                border="none", cursor="pointer",
                _hover={"bg": COLOR_PRIMARY_HOVER},
            ),
            spacing="4", align="center",
        ),
        width="100%", height="100vh", bg=COLOR_BG,
    )


def dashboard() -> rx.Component:
    return rx.cond(
        LoginState.is_authenticated,
        dashboard_content(),
        denied_access(),
    )
