import reflex as rx

from gestor_gastos.states.ajustes import AjustesState
from gestor_gastos.states.movimientos import MovimientoState
from gestor_gastos.states.categorias import CategoriasState
from gestor_gastos.components.styles import (
    COLOR_PRIMARY,
    COLOR_PRIMARY_HOVER,
    COLOR_ERROR,
    COLOR_SECONDARY,
    COLOR_BG,
    COLOR_TEXT,
    COLOR_TEXT_MUTED,
    COLOR_CARD,
    COLOR_BORDER,
    COLOR_INPUT_BG,
)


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
                rx.flex(
                    rx.text("\U0001f4ca", font_size="20px"),
                    rx.text("Resumen", font_size="14px"),
                    direction="row", align="center", gap="3",
                    padding="12px 20px", border_radius="10px",
                    cursor="pointer",
                    _hover={"bg": f"{COLOR_PRIMARY}08"},
                    width="100%",
                    on_click=AjustesState.ir_al_dashboard,
                ),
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
                    rx.text("Ajustes", font_size="14px", font_weight="600"),
                    direction="row", align="center", gap="3",
                    padding="12px 20px", border_radius="10px",
                    bg=f"{COLOR_PRIMARY}10", color=COLOR_PRIMARY,
                    width="100%",
                ),
                rx.flex(
                    rx.text("\U0001f6aa", font_size="20px"),
                    rx.text("Cerrar sesión", font_size="14px"),
                    direction="row", align="center", gap="3",
                    padding="12px 20px", border_radius="10px",
                    color=COLOR_ERROR, cursor="pointer",
                    _hover={"bg": f"{COLOR_ERROR}08"},
                    on_click=AjustesState.toggle_logout_dialog,
                    width="100%",
                ),
                width="100%", padding="0 12px",
            ),
            spacing="0", height="100%", align="stretch",
        ),
        width=SIDEBAR_WIDTH, height="100vh", bg=COLOR_CARD,
        border_right=f"1px solid {COLOR_BORDER}",
        position="fixed", left="0", top="0",
    )


def logout_dialog():
    return rx.cond(
        AjustesState.show_logout_dialog,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.text("\U0001f6aa", font_size="40px"),
                    rx.text("Cerrar sesión", font_size="20px", font_weight="700", color=COLOR_TEXT),
                    rx.text("¿Estás seguro de que quieres cerrar sesión?", font_size="14px", color=COLOR_TEXT_MUTED, text_align="center"),
                    rx.flex(
                        rx.button("Cancelar",
                            on_click=AjustesState.cancel_logout,
                            width="50%", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                            border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                            _hover={"bg": COLOR_BORDER}, aria_label="Cancelar cierre de sesión",
                        ),
                        rx.button("Cerrar sesión",
                            on_click=AjustesState.confirm_logout,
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


def delete_warning_dialog():
    return rx.cond(
        AjustesState.show_delete_dialog & AjustesState.delete_show_warning,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.text("\u26A0\ufe0f", font_size="40px"),
                    rx.text("Eliminar cuenta", font_size="20px", font_weight="700", color=COLOR_ERROR),
                    rx.text(
                        "Esta acción eliminará permanentemente todos tus datos:",
                        font_size="14px", color=COLOR_TEXT, font_weight="600", text_align="center",
                    ),
                    rx.vstack(
                        rx.flex(rx.text("\u2022", color=COLOR_ERROR), rx.text("Todos los movimientos (gastos e ingresos)", font_size="13px", color=COLOR_TEXT_MUTED), gap="2"),
                        rx.flex(rx.text("\u2022", color=COLOR_ERROR), rx.text("Presupuestos y categorías personalizados", font_size="13px", color=COLOR_TEXT_MUTED), gap="2"),
                        rx.flex(rx.text("\u2022", color=COLOR_ERROR), rx.text("Deudas registradas", font_size="13px", color=COLOR_TEXT_MUTED), gap="2"),
                        rx.flex(rx.text("\u2022", color=COLOR_ERROR), rx.text("Fotos de tickets", font_size="13px", color=COLOR_TEXT_MUTED), gap="2"),
                        rx.flex(rx.text("\u2022", color=COLOR_ERROR), rx.text("Configuración y preferencias", font_size="13px", color=COLOR_TEXT_MUTED), gap="2"),
                        align="start", spacing="1", width="100%", padding="8px 16px",
                        bg=f"{COLOR_ERROR}05", border_radius="8px",
                    ),
                    rx.text(
                        "Tienes 30 días de gracia para cancelar la eliminación "
                        "iniciando sesión. Después de ese plazo, los datos se perderán permanentemente.",
                        font_size="13px", color=COLOR_TEXT_MUTED, text_align="center",
                    ),
                    rx.box(
                        rx.text("Contraseña", font_size="14px", font_weight="500", mb="6px", color=COLOR_TEXT),
                        rx.input(
                            value=AjustesState.delete_password,
                            on_change=AjustesState.set_delete_password,
                            type="password",
                            placeholder="Ingresa tu contraseña para confirmar",
                            width="100%", height="48px", font_size="16px",
                            padding="0 16px",
                            border=f"1.5px solid {COLOR_BORDER}",
                            border_color=rx.cond(AjustesState.delete_error != "", COLOR_ERROR, COLOR_BORDER),
                            border_radius="10px", bg=COLOR_INPUT_BG, color=COLOR_TEXT,
                            outline="none", aria_label="Contraseña para eliminar cuenta",
                        ),
                        rx.cond(
                            AjustesState.delete_error != "",
                            rx.text(AjustesState.delete_error, font_size="13px", color=COLOR_ERROR, mt="4px"),
                        ),
                        width="100%",
                    ),
                    rx.flex(
                        rx.button("Cancelar",
                            on_click=AjustesState.hide_delete_dialog,
                            width="50%", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                            border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                            _hover={"bg": COLOR_BORDER}, aria_label="Cancelar",
                        ),
                        rx.cond(
                            AjustesState.delete_loading,
                            rx.button(
                                rx.spinner(color="white", thickness=2),
                                "  Eliminando...",
                                width="50%", height="44px", font_size="14px", font_weight="600",
                                border_radius="10px", bg=COLOR_ERROR, color="white", opacity=0.7,
                                cursor="not-allowed", disabled=True, aria_label="Eliminando cuenta",
                            ),
                            rx.button("Confirmar eliminación",
                                on_click=AjustesState.confirm_deletion,
                                width="50%", height="44px", font_size="14px", font_weight="600",
                                border_radius="10px", bg=COLOR_ERROR, color="white",
                                border="none", cursor="pointer",
                                _hover={"opacity": 0.9}, aria_label="Confirmar eliminación de cuenta",
                            ),
                        ),
                        gap="3", width="100%", mt="8px",
                    ),
                    spacing="3", width="100%", align="center",
                ),
                bg=COLOR_CARD, border_radius="16px", padding="32px",
                width="100%", max_width="440px", box_shadow="0 20px 60px rgba(0,0,0,0.15)",
            ),
            position="fixed", top="0", left="0", width="100vw", height="100vh",
            bg="rgba(0,0,0,0.4)", display="flex", align_items="center",
            justify_content="center", z_index="1000",
        ),
    )


def mensaje_exito():
    return rx.cond(
        AjustesState.delete_success != "",
        rx.box(
            rx.flex(
                rx.text("\u2713", font_size="16px", color=COLOR_SECONDARY, font_weight="700"),
                rx.text(AjustesState.delete_success, font_size="14px", color=COLOR_SECONDARY),
                direction="row", align="center", gap="2", wrap="wrap",
            ),
            bg=f"{COLOR_SECONDARY}10",
            border=f"1px solid {COLOR_SECONDARY}30",
            border_radius="10px", padding="12px 16px", mb="20px",
        ),
    )


def mensaje_cancelacion():
    return rx.cond(
        AjustesState.delete_cancel_message != "",
        rx.box(
            rx.flex(
                rx.text("\u2713", font_size="16px", color=COLOR_SECONDARY, font_weight="700"),
                rx.text(AjustesState.delete_cancel_message, font_size="14px", color=COLOR_SECONDARY),
                direction="row", align="center", gap="2", wrap="wrap",
            ),
            bg=f"{COLOR_SECONDARY}10",
            border=f"1px solid {COLOR_SECONDARY}30",
            border_radius="10px", padding="12px 16px", mb="20px",
        ),
    )


def seccion_privacidad():
    return rx.box(
        rx.text("Privacidad", font_size="18px", font_weight="700", color=COLOR_TEXT, mb="16px"),
        rx.box(
            rx.flex(
                rx.box(
                    rx.text("Eliminar cuenta", font_size="16px", font_weight="600", color=COLOR_TEXT),
                    rx.text(
                        "Solicita la eliminación permanente de tu cuenta y todos tus datos. "
                        "Tendrás 30 días para cancelar esta solicitud.",
                        font_size="13px", color=COLOR_TEXT_MUTED, mt="4px",
                    ),
                    flex="1",
                ),
                rx.button(
                    "Eliminar cuenta",
                    on_click=AjustesState.show_warning,
                    height="40px", font_size="13px", font_weight="600",
                    border_radius="8px", bg=COLOR_ERROR, color="white",
                    border="none", cursor="pointer", padding="0 20px",
                    _hover={"opacity": 0.9}, aria_label="Solicitar eliminación de cuenta",
                ),
                justify="between", align="center", wrap="wrap", gap="3",
            ),
            bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
            border_radius="12px", padding="20px",
        ),
    )


def ajustes() -> rx.Component:
    return rx.box(
        sidebar(),
        logout_dialog(),
        delete_warning_dialog(),
        rx.box(
            rx.vstack(
                rx.text("Ajustes", font_size="24px", font_weight="700", color=COLOR_TEXT),
                rx.text("Administra tu cuenta y preferencias", font_size="14px", color=COLOR_TEXT_MUTED, mb="8px"),
                mensaje_exito(),
                mensaje_cancelacion(),
                seccion_privacidad(),
                spacing="6", width="100%",
            ),
            margin_left=SIDEBAR_WIDTH, padding="32px",
            min_height="100vh", bg=COLOR_BG,
        ),
        width="100%",
    )
