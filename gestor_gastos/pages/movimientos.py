import reflex as rx

from gestor_gastos.states.movimientos import MovimientoState, MESES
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
                    on_click=MovimientoState.ir_al_dashboard,
                    width="100%",
                ),
                sidebar_item("\U0001f4b8", "Movimientos", active=True),
                sidebar_item("\U0001f4b0", "Presupuestos"),
                sidebar_item("\U0001f4cb", "Categorías"),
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
                    on_click=MovimientoState.ir_a_ajustes,
                    width="100%",
                ),
                rx.flex(
                    rx.text("\U0001f6aa", font_size="20px"),
                    rx.text("Cerrar sesión", font_size="14px"),
                    direction="row", align="center", gap="3",
                    padding="12px 20px", border_radius="10px",
                    color=COLOR_ERROR, cursor="pointer",
                    _hover={"bg": f"{COLOR_ERROR}08"},
                    on_click=MovimientoState.toggle_logout_dialog,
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
        MovimientoState.show_logout_dialog,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.text("\U0001f6aa", font_size="40px"),
                    rx.text("Cerrar sesión", font_size="20px", font_weight="700", color=COLOR_TEXT),
                    rx.text("¿Estás seguro de que quieres cerrar sesión?", font_size="14px", color=COLOR_TEXT_MUTED, text_align="center"),
                    rx.flex(
                        rx.button("Cancelar",
                            on_click=MovimientoState.cancel_logout,
                            width="50%", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                            border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                            _hover={"bg": COLOR_BORDER}, aria_label="Cancelar cierre de sesión",
                        ),
                        rx.button("Cerrar sesión",
                            on_click=MovimientoState.confirm_logout,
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


def tipo_toggle():
    return rx.flex(
        rx.button("Gasto",
            on_click=MovimientoState.set_tipo("gasto"),
            height="44px", font_size="14px", font_weight="600",
            flex="1", border_radius="8px 0 0 8px",
            bg=rx.cond(MovimientoState.tipo == "gasto", COLOR_ERROR, COLOR_BG),
            color=rx.cond(MovimientoState.tipo == "gasto", "white", COLOR_TEXT),
            border=f"1px solid {rx.cond(MovimientoState.tipo == 'gasto', COLOR_ERROR, COLOR_BORDER)}",
            cursor="pointer",
            _hover={"opacity": 0.9},
        ),
        rx.button("Ingreso",
            on_click=MovimientoState.set_tipo("ingreso"),
            height="44px", font_size="14px", font_weight="600",
            flex="1", border_radius="0 8px 8px 0",
            bg=rx.cond(MovimientoState.tipo == "ingreso", COLOR_SECONDARY, COLOR_BG),
            color=rx.cond(MovimientoState.tipo == "ingreso", "white", COLOR_TEXT),
            border=f"1px solid {rx.cond(MovimientoState.tipo == 'ingreso', COLOR_SECONDARY, COLOR_BORDER)}",
            cursor="pointer",
            _hover={"opacity": 0.9},
        ),
        width="100%", mb="20px",
    )


def monto_field():
    has_error = MovimientoState.error_monto != ""
    return rx.box(
        rx.text("Monto", font_size="14px", font_weight="500", mb="6px", color=COLOR_TEXT),
        rx.input(
            value=MovimientoState.monto,
            on_change=MovimientoState.set_monto,
            type="text", input_mode="decimal",
            placeholder="0.00",
            width="100%", height="48px", font_size="16px",
            padding="0 16px",
            border=f"1.5px solid {COLOR_BORDER}",
            border_color=rx.cond(has_error, COLOR_ERROR, COLOR_BORDER),
            border_radius="10px", bg=COLOR_INPUT_BG, color=COLOR_TEXT,
            outline="none",
        ),
        rx.cond(
            MovimientoState.error_monto != "",
            rx.text(MovimientoState.error_monto, font_size="13px", color=COLOR_ERROR, mt="4px"),
        ),
        mb="16px",
    )


def categoria_field():
    return rx.cond(
        MovimientoState.tipo == "gasto",
        rx.box(
            rx.text("Categoría", font_size="14px", font_weight="500", mb="6px", color=COLOR_TEXT),
            rx.select(
                items=MovimientoState.categoria_opciones,
                value=MovimientoState.categoria_nombre,
                on_change=MovimientoState.set_categoria_nombre,
                placeholder="Selecciona una categoría",
                width="100%", height="48px", font_size="14px",
                border=f"1.5px solid {COLOR_BORDER}",
                border_color=rx.cond(MovimientoState.error_categoria != "", COLOR_ERROR, COLOR_BORDER),
                border_radius="10px", bg=COLOR_INPUT_BG, color=COLOR_TEXT,
                outline="none",
            ),
            rx.cond(
                MovimientoState.error_categoria != "",
                rx.text(MovimientoState.error_categoria, font_size="13px", color=COLOR_ERROR, mt="4px"),
            ),
            mb="16px",
        ),
    )


def concepto_field():
    return rx.cond(
        MovimientoState.tipo == "ingreso",
        rx.box(
            rx.text("Concepto", font_size="14px", font_weight="500", mb="6px", color=COLOR_TEXT),
            rx.input(
                value=MovimientoState.concepto,
                on_change=MovimientoState.set_concepto,
                type="text",
                placeholder="Ej: Sueldo Mayo",
                width="100%", height="48px", font_size="16px",
                padding="0 16px",
                border=f"1.5px solid {COLOR_BORDER}",
                border_color=rx.cond(MovimientoState.error_concepto != "", COLOR_ERROR, COLOR_BORDER),
                border_radius="10px", bg=COLOR_INPUT_BG, color=COLOR_TEXT,
                outline="none",
            ),
            rx.cond(
                MovimientoState.error_concepto != "",
                rx.text(MovimientoState.error_concepto, font_size="13px", color=COLOR_ERROR, mt="4px"),
            ),
            mb="16px",
        ),
    )


def fecha_field():
    has_error = MovimientoState.error_fecha != ""
    return rx.box(
        rx.text("Fecha", font_size="14px", font_weight="500", mb="6px", color=COLOR_TEXT),
        rx.input(
            value=MovimientoState.fecha,
            on_change=MovimientoState.set_fecha,
            type="date",
            width="100%", height="48px", font_size="16px",
            padding="0 16px",
            border=f"1.5px solid {COLOR_BORDER}",
            border_color=rx.cond(has_error, COLOR_ERROR, COLOR_BORDER),
            border_radius="10px", bg=COLOR_INPUT_BG, color=COLOR_TEXT,
            outline="none",
        ),
        rx.cond(
            MovimientoState.error_fecha != "",
            rx.text(MovimientoState.error_fecha, font_size="13px", color=COLOR_ERROR, mt="4px"),
        ),
        mb="16px",
    )


def descripcion_field():
    return rx.cond(
        MovimientoState.tipo == "gasto",
        rx.box(
            rx.text("Descripción", font_size="14px", font_weight="500", mb="6px", color=COLOR_TEXT),
            rx.text_area(
                value=MovimientoState.descripcion,
                on_change=MovimientoState.set_descripcion,
                placeholder="Opcional, máximo 300 caracteres",
                width="100%", min_height="80px", font_size="14px",
                padding="12px 16px",
                border=f"1.5px solid {COLOR_BORDER}",
                border_radius="10px", bg=COLOR_INPUT_BG, color=COLOR_TEXT,
                outline="none", resize="vertical",
            ),
            mb="16px",
        ),
    )


def recurrente_checkbox():
    return rx.cond(
        MovimientoState.tipo == "ingreso",
        rx.flex(
            rx.checkbox(
                checked=MovimientoState.es_recurrente,
                on_change=MovimientoState.set_es_recurrente,
            ),
            rx.text("Este ingreso se repite cada mes", font_size="13px", color=COLOR_TEXT_MUTED),
            direction="row", align="center", gap="2", mb="16px",
        ),
    )


def future_warning():
    return rx.cond(
        MovimientoState.show_future_warning,
        rx.box(
            rx.flex(
                rx.text("\u26A0\ufe0f", font_size="14px"),
                rx.text("¿Estás registrando un movimiento futuro?", font_size="13px", color="#D97706"),
                direction="row", align="center", gap="2",
            ),
            bg="#FFFBEB", border="1px solid #FDE68A",
            border_radius="8px", padding="10px 14px", mb="16px",
        ),
    )


def success_toast():
    return rx.cond(
        MovimientoState.success_message != "",
        rx.box(
            rx.flex(
                rx.text("\u2713", font_size="16px", color=COLOR_SECONDARY, font_weight="700"),
                rx.text(MovimientoState.success_message, font_size="14px", color=COLOR_SECONDARY),
                direction="row", align="center", gap="2",
            ),
            bg=f"{COLOR_SECONDARY}10",
            border=f"1px solid {COLOR_SECONDARY}30",
            border_radius="10px", padding="12px 16px", mb="20px",
        ),
    )


def formulario():
    return rx.box(
        rx.text("Nuevo movimiento", font_size="18px", font_weight="700", color=COLOR_TEXT, mb="16px"),
        rx.box(
            tipo_toggle(),
            success_toast(),
            future_warning(),
            monto_field(),
            categoria_field(),
            concepto_field(),
            fecha_field(),
            descripcion_field(),
            recurrente_checkbox(),
            rx.flex(
                rx.button("Cancelar",
                    on_click=MovimientoState.reset_form,
                    height="44px", font_size="14px", font_weight="600",
                    flex="1", border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                    border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                    _hover={"bg": COLOR_BORDER}, aria_label="Cancelar",
                ),
                rx.cond(
                    MovimientoState.loading,
                    rx.button(
                        rx.spinner(color="white", thickness=2),
                        "  Guardando...",
                        flex="1", height="44px", font_size="14px", font_weight="600",
                        border_radius="10px", bg=COLOR_PRIMARY, color="white", opacity=0.7,
                        cursor="not-allowed", disabled=True, aria_label="Guardando movimiento",
                    ),
                    rx.button("Guardar",
                        on_click=MovimientoState.registrar,
                        flex="1", height="44px", font_size="14px", font_weight="600",
                        border_radius="10px", bg=COLOR_PRIMARY, color="white",
                        border="none", cursor="pointer",
                        _hover={"bg": COLOR_PRIMARY_HOVER}, aria_label="Guardar movimiento",
                    ),
                ),
                gap="3", width="100%",
            ),
            bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
            border_radius="12px", padding="24px",
        ),
    )


def recent_movements():
    return rx.box(
        rx.text("Movimientos recientes", font_size="18px", font_weight="700", color=COLOR_TEXT, mb="16px"),
        rx.cond(
            MovimientoState.movimientos_recientes == [],
            rx.box(
                rx.text("Aún no has registrado movimientos", font_size="14px", color=COLOR_TEXT_MUTED, text_align="center", padding="40px 20px"),
                bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
                border_radius="12px", text_align="center",
            ),
            rx.box(
                rx.foreach(
                    MovimientoState.movimientos_recientes,
                    lambda m: rx.box(
                        rx.flex(
                            rx.text(
                                rx.cond(m["tipo"] == "gasto", "🔴", "\U0001f7e2"),
                                font_size="16px",
                            ),
                            rx.box(
                                rx.text(
                                    rx.cond(m["tipo"] == "gasto", m["categoria_nombre"], m["concepto"]),
                                    font_size="14px", font_weight="500", color=COLOR_TEXT,
                                ),
                                rx.text(m["fecha"], font_size="12px", color=COLOR_TEXT_MUTED),
                                flex="1",
                            ),
                            rx.text(
                                rx.cond(
                                    m["tipo"] == "gasto",
                                    f"-S/ {m['monto']:,.2f}",
                                    f"+S/ {m['monto']:,.2f}",
                                ),
                                font_size="15px", font_weight="600",
                                color=rx.cond(m["tipo"] == "gasto", COLOR_ERROR, COLOR_SECONDARY),
                            ),
                            direction="row", align="center", gap="3",
                            padding="14px 0",
                            border_bottom=f"1px solid {COLOR_BORDER}",
                        ),
                    ),
                ),
                bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
                border_radius="12px", padding="4px 20px",
            ),
        ),
    )


def denied_access():
    return rx.center(
        rx.vstack(
            rx.text("\U0001f512", font_size="48px"),
            rx.text("Acceso denegado", font_size="24px", font_weight="700", color=COLOR_TEXT),
            rx.text("Debes iniciar sesión para acceder a esta página", font_size="14px", color=COLOR_TEXT_MUTED, text_align="center"),
            rx.button(
                "Iniciar sesión",
                on_click=MovimientoState.ir_al_login,
                width="200px", height="44px", font_size="14px", font_weight="600",
                border_radius="10px", bg=COLOR_PRIMARY, color="white",
                border="none", cursor="pointer",
                _hover={"bg": COLOR_PRIMARY_HOVER},
            ),
            spacing="4", align="center",
        ),
        width="100%", height="100vh", bg=COLOR_BG,
    )


def movimientos_page() -> rx.Component:
    return rx.cond(
        MovimientoState.is_authenticated,
        rx.box(
            sidebar(),
            logout_dialog(),
            rx.box(
                rx.vstack(
                    rx.text("Movimientos", font_size="24px", font_weight="700", color=COLOR_TEXT),
                    rx.text("Registra y administra tus gastos e ingresos", font_size="14px", color=COLOR_TEXT_MUTED, mb="8px"),
                    formulario(),
                    recent_movements(),
                    spacing="6", width="100%",
                ),
                margin_left=SIDEBAR_WIDTH, padding="32px",
                min_height="100vh", bg=COLOR_BG,
            ),
            width="100%",
        ),
        denied_access(),
    )


movimientos = movimientos_page
