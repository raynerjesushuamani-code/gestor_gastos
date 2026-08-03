import reflex as rx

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
                    on_click=CategoriasState.ir_al_dashboard,
                    width="100%",
                ),
                rx.flex(
                    rx.text("\U0001f4b8", font_size="20px"),
                    rx.text("Movimientos", font_size="14px"),
                    direction="row", align="center", gap="3",
                    padding="12px 20px", border_radius="10px",
                    cursor="pointer",
                    _hover={"bg": f"{COLOR_PRIMARY}08"},
                    on_click=CategoriasState.ir_a_movimientos,
                    width="100%",
                ),
                sidebar_item("\U0001f4b0", "Presupuestos"),
                sidebar_item("\U0001f4cb", "Categorías", active=True),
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
                    on_click=CategoriasState.ir_a_ajustes,
                    width="100%",
                ),
                rx.flex(
                    rx.text("\U0001f6aa", font_size="20px"),
                    rx.text("Cerrar sesión", font_size="14px"),
                    direction="row", align="center", gap="3",
                    padding="12px 20px", border_radius="10px",
                    color=COLOR_ERROR, cursor="pointer",
                    _hover={"bg": f"{COLOR_ERROR}08"},
                    on_click=CategoriasState.toggle_logout_dialog,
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
        CategoriasState.show_logout_dialog,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.text("\U0001f6aa", font_size="40px"),
                    rx.text("Cerrar sesión", font_size="20px", font_weight="700", color=COLOR_TEXT),
                    rx.text("¿Estás seguro de que quieres cerrar sesión?", font_size="14px", color=COLOR_TEXT_MUTED, text_align="center"),
                    rx.flex(
                        rx.button("Cancelar",
                            on_click=CategoriasState.cancel_logout,
                            width="50%", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                            border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                            _hover={"bg": COLOR_BORDER}, aria_label="Cancelar cierre de sesión",
                        ),
                        rx.button("Cerrar sesión",
                            on_click=CategoriasState.confirm_logout,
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


def stat_card(titulo, valor, color):
    return rx.box(
        rx.text(titulo, font_size="13px", color=COLOR_TEXT_MUTED, mb="4px"),
        rx.text(valor, font_size="22px", font_weight="700", color=color),
        flex="1", bg=COLOR_CARD, border_radius="12px", padding="20px",
        box_shadow="0 1px 4px rgba(0,0,0,0.04)",
    )


def donut_chart():
    return rx.center(
        rx.box(
            rx.center(
                rx.vstack(
                    rx.text("Total gastado", font_size="12px", font_weight="600", color=COLOR_TEXT_MUTED),
                    rx.text(
                        f"S/ {CategoriasState.total_gastos_categorias:,.2f}",
                        font_size="22px", font_weight="700", color=COLOR_TEXT,
                    ),
                    spacing="1", align="center",
                ),
                width="150px", height="150px",
            ),
            width="150px", height="150px",
            border_radius="50%",
            bg=COLOR_CARD,
            box_shadow="0 0 0 6px rgba(255,255,255,0.85)",
        ),
        width="230px", height="230px",
        border_radius="50%",
        background=CategoriasState.pie_gradient,
    )


def item_categoria(item):
    return rx.box(
        rx.flex(
            rx.box(
                rx.text(item["icono"], font_size="18px"),
                width="40px", height="40px",
                bg=f"{item['color']}18",
                border_radius="10px",
                display="flex", align_items="center", justify_content="center",
            ),
            rx.box(
                rx.text(item["nombre"], font_size="14px", font_weight="500", color=COLOR_TEXT),
                rx.box(
                    rx.box(
                        width=f"{item['porcentaje']}%",
                        height="6px",
                        bg=item["color"],
                        border_radius="999px",
                    ),
                    width="100%", height="6px", bg=COLOR_INPUT_BG,
                    border_radius="999px", mt="6px",
                ),
                flex="1",
            ),
            rx.box(
                rx.text(f"{item['porcentaje']}%", font_size="13px", color=COLOR_TEXT_MUTED),
                rx.text(f"S/ {item['total']:,.2f}", font_size="15px", font_weight="600", color=COLOR_TEXT),
                text_align="right",
            ),
            direction="row", align="center", gap="3",
            padding="14px 0",
            border_bottom=f"1px solid {COLOR_BORDER}",
        ),
        on_click=CategoriasState.ver_movimientos(item["id"]),
        cursor="pointer",
        _hover={"bg": f"{COLOR_PRIMARY}04"},
        aria_label=f"Ver movimientos de {item['nombre']}",
    )


def item_movimiento_categoria(m):
    return rx.flex(
        rx.text(m["fecha"], font_size="13px", color=COLOR_TEXT_MUTED, width="100px"),
        rx.text(
            rx.cond(m["concepto"] != "", m["concepto"], "Sin descripción"),
            font_size="14px", color=COLOR_TEXT, flex="1",
        ),
        rx.text(f"-S/ {m['monto']:,.2f}", font_size="14px", font_weight="600", color=COLOR_ERROR),
        direction="row", align="center", gap="3", width="100%",
        padding="10px 0",
        border_bottom=f"1px solid {COLOR_BORDER}",
    )


def movimientos_dialog():
    return rx.cond(
        CategoriasState.mostrar_movimientos,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.flex(
                        rx.flex(
                            rx.text(CategoriasState.categoria_activa["icono"], font_size="22px"),
                            rx.text(CategoriasState.categoria_activa["nombre"], font_size="20px", font_weight="700", color=COLOR_TEXT),
                            direction="row", align="center", gap="3", flex="1",
                        ),
                        rx.text("\u2716", font_size="18px", color=COLOR_TEXT_MUTED, cursor="pointer",
                                on_click=CategoriasState.cerrar_movimientos, aria_label="Cerrar movimientos"),
                        direction="row", align="center", width="100%",
                    ),
                    rx.foreach(
                        CategoriasState.movimientos_categoria,
                        lambda m: item_movimiento_categoria(m),
                    ),
                    rx.button("Cerrar",
                        on_click=CategoriasState.cerrar_movimientos,
                        width="100%", height="44px", font_size="14px", font_weight="600",
                        border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                        border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                        _hover={"bg": COLOR_BORDER}, aria_label="Cerrar movimientos",
                        mt="8px",
                    ),
                    spacing="3", width="100%", align="stretch",
                ),
                bg=COLOR_CARD, border_radius="16px", padding="28px",
                width="100%", max_width="520px", box_shadow="0 20px 60px rgba(0,0,0,0.15)",
            ),
            position="fixed", top="0", left="0", width="100vw", height="100vh",
            bg="rgba(0,0,0,0.4)", display="flex", align_items="center",
            justify_content="center", z_index="1000",
        ),
    )


def estado_vacio():
    return rx.box(
        rx.vstack(
            rx.text("\U0001f331", font_size="48px"),
            rx.text("Aún no hay gastos este mes", font_size="20px", font_weight="700", color=COLOR_TEXT),
            rx.text(
                "Cuando registres gastos, aquí verás el detalle de cada categoría y en qué se va tu dinero.",
                font_size="14px", color=COLOR_TEXT_MUTED, text_align="center", max_width="360px",
            ),
            rx.button("+ Registrar gasto",
                on_click=CategoriasState.ir_a_movimientos,
                height="44px", font_size="14px", font_weight="600",
                border_radius="10px", bg=COLOR_PRIMARY, color="white",
                border="none", cursor="pointer",
                _hover={"bg": COLOR_PRIMARY_HOVER},
            ),
            spacing="4", align="center",
            padding="48px 20px", width="100%",
        ),
        bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
        border_radius="12px", width="100%",
    )


def denied_access():
    return rx.center(
        rx.vstack(
            rx.text("\U0001f512", font_size="48px"),
            rx.text("Acceso denegado", font_size="24px", font_weight="700", color=COLOR_TEXT),
            rx.text("Debes iniciar sesión para acceder a esta página", font_size="14px", color=COLOR_TEXT_MUTED, text_align="center"),
            rx.button(
                "Iniciar sesión",
                on_click=CategoriasState.ir_al_login,
                width="200px", height="44px", font_size="14px", font_weight="600",
                border_radius="10px", bg=COLOR_PRIMARY, color="white",
                border="none", cursor="pointer",
                _hover={"bg": COLOR_PRIMARY_HOVER},
            ),
            spacing="4", align="center",
        ),
        width="100%", height="100vh", bg=COLOR_BG,
    )


def categorias_page() -> rx.Component:
    return rx.cond(
        CategoriasState.is_authenticated,
        rx.box(
            sidebar(),
            logout_dialog(),
            movimientos_dialog(),
            rx.box(
                rx.vstack(
                    rx.flex(
                        rx.box(
                            rx.text("Detalle por categoría", font_size="24px", font_weight="700", color=COLOR_TEXT),
                            rx.text(
                                "Toca una categoría para ver sus movimientos",
                                font_size="14px", color=COLOR_TEXT_MUTED,
                            ),
                        ),
                        justify="between", align="center", width="100%",
                    ),
                    rx.flex(
                        rx.button(
                            "\u25C0",
                            on_click=CategoriasState.mes_anterior,
                            width="36px", height="36px", font_size="14px",
                            border_radius="8px", bg=COLOR_CARD, color=COLOR_TEXT,
                            border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                            _hover={"bg": COLOR_BORDER},
                            aria_label="Mes anterior",
                        ),
                        rx.text(
                            CategoriasState.mes_label,
                            font_size="16px", font_weight="600", color=COLOR_TEXT,
                            min_width="160px", text_align="center",
                        ),
                        rx.button(
                            "\u25B6",
                            on_click=CategoriasState.mes_siguiente,
                            width="36px", height="36px", font_size="14px",
                            border_radius="8px", bg=COLOR_CARD, color=COLOR_TEXT,
                            border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                            _hover={"bg": COLOR_BORDER},
                            aria_label="Mes siguiente",
                        ),
                        justify="center", align="center", gap="3", width="100%",
                    ),
                    rx.cond(
                        CategoriasState.hay_gastos,
                        rx.vstack(
                            rx.flex(
                                stat_card("Total gastado", f"S/ {CategoriasState.total_gastos_categorias:,.2f}", COLOR_ERROR),
                                stat_card("Categorías con gastos", CategoriasState.cantidad_categorias, COLOR_PRIMARY),
                                direction="row", gap="4", width="100%",
                            ),
                            rx.flex(
                                donut_chart(),
                                rx.box(
                                    rx.foreach(
                                        CategoriasState.resumen_categorias,
                                        lambda c: item_categoria(c),
                                    ),
                                    bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
                                    border_radius="12px", padding="4px 20px",
                                    flex="1",
                                ),
                                direction="row", gap="6", align_items="flex-start",
                                width="100%", flex_wrap="wrap",
                            ),
                            spacing="5", width="100%",
                        ),
                        estado_vacio(),
                    ),
                    spacing="6", width="100%",
                ),
                margin_left=SIDEBAR_WIDTH, padding="32px",
                min_height="100vh", bg=COLOR_BG,
            ),
            width="100%",
        ),
        denied_access(),
    )


categorias = categorias_page
