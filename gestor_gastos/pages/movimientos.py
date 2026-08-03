import reflex as rx

from gestor_gastos.states.movimientos import (
    MovimientoState,
    MESES,
    MESES_OPCIONES,
    ANIOS_OPCIONES,
    OPCIONES_ORDEN,
)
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
                    on_click=MovimientoState.ir_al_dashboard,
                    width="100%",
                ),
                sidebar_item("\U0001f4b8", "Movimientos", active=True),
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
        rx.flex(
            rx.text(
                rx.cond(
                    MovimientoState.editando_id != 0,
                    "Editar movimiento",
                    "Nuevo movimiento",
                ),
                font_size="18px", font_weight="700", color=COLOR_TEXT, flex="1",
            ),
            rx.cond(
                MovimientoState.editando_id != 0,
                rx.text(
                    "\u2716",
                    font_size="16px", color=COLOR_TEXT_MUTED, cursor="pointer",
                    on_click=MovimientoState.cancelar_edicion, aria_label="Salir de edición",
                ),
            ),
            direction="row", align="center", width="100%", mb="16px",
        ),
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
                    on_click=MovimientoState.pedir_confirmacion_cancelar,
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
                    rx.cond(
                        MovimientoState.editando_id != 0,
                        rx.button("Actualizar",
                            on_click=MovimientoState.actualizar,
                            flex="1", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_PRIMARY, color="white",
                            border="none", cursor="pointer",
                            _hover={"bg": COLOR_PRIMARY_HOVER}, aria_label="Actualizar movimiento",
                        ),
                        rx.button("Guardar",
                            on_click=MovimientoState.registrar,
                            flex="1", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_PRIMARY, color="white",
                            border="none", cursor="pointer",
                            _hover={"bg": COLOR_PRIMARY_HOVER}, aria_label="Guardar movimiento",
                        ),
                    ),
                ),
                gap="3", width="100%",
            ),
            bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
            border_radius="12px", padding="24px",
        ),
        id="formulario-movimiento",
    )


def total_card(titulo, valor, signo, color):
    return rx.box(
        rx.text(titulo, font_size="12px", font_weight="600", color=COLOR_TEXT_MUTED, mb="4px"),
        rx.text(
            f"{signo}S/ {valor:,.2f}",
            font_size="20px", font_weight="700", color=color,
        ),
        flex="1", bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
        border_radius="12px", padding="16px",
    )


def totales_filtrados():
    return rx.flex(
        total_card("Ingresos", MovimientoState.total_ingresos_filtrados, "+", COLOR_SECONDARY),
        total_card("Gastos", MovimientoState.total_gastos_filtrados, "-", COLOR_ERROR),
        rx.box(
            rx.text("Saldo", font_size="12px", font_weight="600", color=COLOR_TEXT_MUTED, mb="4px"),
            rx.text(
                rx.cond(
                    MovimientoState.saldo_filtrado >= 0,
                    f"+S/ {MovimientoState.saldo_filtrado:,.2f}",
                    f"-S/ {abs(MovimientoState.saldo_filtrado):,.2f}",
                ),
                font_size="20px", font_weight="700",
                color=rx.cond(MovimientoState.saldo_filtrado >= 0, COLOR_SECONDARY, COLOR_ERROR),
            ),
            flex="1", bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
            border_radius="12px", padding="16px",
        ),
        direction="row", gap="4", width="100%", mb="16px",
    )


def campo_filtro(titulo, children):
    return rx.box(
        rx.text(titulo, font_size="12px", font_weight="600", color=COLOR_TEXT_MUTED, mb="6px"),
        children,
        flex="1", min_width="140px",
    )


def tipo_filtro_button(label, value):
    return rx.button(
        label,
        on_click=MovimientoState.set_filtro_tipo(value),
        height="44px", font_size="13px", font_weight="600",
        border_radius="8px",
        bg=rx.cond(MovimientoState.filtro_tipo == value, COLOR_PRIMARY, COLOR_BG),
        color=rx.cond(MovimientoState.filtro_tipo == value, "white", COLOR_TEXT),
        border=f"1px solid {rx.cond(MovimientoState.filtro_tipo == value, COLOR_PRIMARY, COLOR_BORDER)}",
        cursor="pointer",
        _hover={"opacity": 0.9},
    )


def filtros_bar():
    return rx.box(
        rx.text("Filtros", font_size="16px", font_weight="700", color=COLOR_TEXT, mb="14px"),
        rx.flex(
            campo_filtro(
                "Mes",
                rx.select(
                    items=MESES_OPCIONES,
                    value=rx.cond(MovimientoState.filtro_mes == 0, "Todos los meses", rx.Var.create(MESES)[MovimientoState.filtro_mes]),
                    on_change=MovimientoState.set_filtro_mes,
                    width="100%", height="44px", font_size="13px",
                    border=f"1.5px solid {COLOR_BORDER}", border_radius="10px",
                    bg=COLOR_INPUT_BG, color=COLOR_TEXT, outline="none",
                ),
            ),
            campo_filtro(
                "Año",
                rx.select(
                    items=ANIOS_OPCIONES,
                    value=rx.cond(MovimientoState.filtro_anio == 0, "Todos los años", str(MovimientoState.filtro_anio)),
                    on_change=MovimientoState.set_filtro_anio,
                    width="100%", height="44px", font_size="13px",
                    border=f"1.5px solid {COLOR_BORDER}", border_radius="10px",
                    bg=COLOR_INPUT_BG, color=COLOR_TEXT, outline="none",
                ),
            ),
            campo_filtro(
                "Tipo",
                rx.flex(
                    tipo_filtro_button("Todos", "todos"),
                    tipo_filtro_button("Gastos", "gasto"),
                    tipo_filtro_button("Ingresos", "ingreso"),
                    direction="row", gap="2",
                ),
            ),
            campo_filtro(
                "Categoría",
                rx.select(
                    items=MovimientoState.categoria_filtro_opciones,
                    value=MovimientoState.filtro_categoria,
                    on_change=MovimientoState.set_filtro_categoria,
                    width="100%", height="44px", font_size="13px",
                    border=f"1.5px solid {COLOR_BORDER}", border_radius="10px",
                    bg=COLOR_INPUT_BG, color=COLOR_TEXT, outline="none",
                ),
            ),
            campo_filtro(
                "Ordenar por",
                rx.select(
                    items=OPCIONES_ORDEN,
                    value=MovimientoState.orden,
                    on_change=MovimientoState.set_orden,
                    width="100%", height="44px", font_size="13px",
                    border=f"1.5px solid {COLOR_BORDER}", border_radius="10px",
                    bg=COLOR_INPUT_BG, color=COLOR_TEXT, outline="none",
                ),
            ),
            direction="row", gap="3", flex_wrap="wrap", width="100%",
        ),
        rx.flex(
            rx.input(
                value=MovimientoState.busqueda,
                on_change=MovimientoState.set_busqueda,
                type="text",
                placeholder="🔍 Buscar por descripción o categoría",
                flex="2", min_width="200px", height="44px", font_size="14px",
                padding="0 14px",
                border=f"1.5px solid {COLOR_BORDER}", border_radius="10px",
                bg=COLOR_INPUT_BG, color=COLOR_TEXT, outline="none",
            ),
            rx.box(
                rx.text("Desde", font_size="12px", font_weight="600", color=COLOR_TEXT_MUTED, mb="4px"),
                rx.input(
                    value=MovimientoState.filtro_desde,
                    on_change=MovimientoState.set_filtro_desde,
                    type="date",
                    height="44px", font_size="13px", width="100%",
                    border=f"1.5px solid {COLOR_BORDER}", border_radius="10px",
                    bg=COLOR_INPUT_BG, color=COLOR_TEXT, outline="none", padding="0 10px",
                ),
            ),
            rx.box(
                rx.text("Hasta", font_size="12px", font_weight="600", color=COLOR_TEXT_MUTED, mb="4px"),
                rx.input(
                    value=MovimientoState.filtro_hasta,
                    on_change=MovimientoState.set_filtro_hasta,
                    type="date",
                    height="44px", font_size="13px", width="100%",
                    border=f"1.5px solid {COLOR_BORDER}", border_radius="10px",
                    bg=COLOR_INPUT_BG, color=COLOR_TEXT, outline="none", padding="0 10px",
                ),
            ),
            rx.button(
                "Limpiar filtros",
                on_click=MovimientoState.reset_filtros,
                height="44px", font_size="13px", font_weight="600",
                border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                _hover={"bg": COLOR_BORDER}, align_self="flex-end",
            ),
            direction="row", gap="3", flex_wrap="wrap", align_items="flex-end",
            mt="14px", width="100%",
        ),
        bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
        border_radius="12px", padding="20px", mb="16px",
    )


def item_movimiento(m):
    return rx.box(
        rx.flex(
            rx.text(
                rx.cond(m["tipo"] == "gasto", m["categoria_icono"], "\U0001f7e2"),
                font_size="18px",
            ),
            rx.box(
                rx.flex(
                    rx.text(
                        rx.cond(m["tipo"] == "gasto", m["categoria_nombre"], m["concepto"]),
                        font_size="14px", font_weight="500", color=COLOR_TEXT,
                    ),
                    rx.cond(
                        m["es_recurrente"],
                        rx.text("\U0001f501", font_size="13px", aria_label="Recurrente"),
                    ),
                    direction="row", align="center", gap="2",
                ),
                rx.text(m["fecha"], font_size="12px", color=COLOR_TEXT_MUTED),
                flex="1",
            ),
            rx.box(
                rx.text("\u270f\ufe0f", font_size="15px"),
                padding="6px", border_radius="8px",
                cursor="pointer",
                _hover={"bg": f"{COLOR_PRIMARY}10"},
                on_click=MovimientoState.abrir_edicion(m["id"]),
                aria_label="Editar movimiento",
            ),
            rx.box(
                rx.text("\U0001f5d1\ufe0f", font_size="15px"),
                padding="6px", border_radius="8px",
                cursor="pointer",
                _hover={"bg": f"{COLOR_ERROR}10"},
                on_click=MovimientoState.pedir_eliminacion(m["id"]),
                aria_label="Eliminar movimiento",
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
        on_click=MovimientoState.abrir_detalle(m["id"]),
        cursor="pointer",
        _hover={"bg": f"{COLOR_PRIMARY}04"},
    )


def estado_vacio():
    return rx.box(
        rx.vstack(
            rx.text("\U0001f389", font_size="48px"),
            rx.text("¡Todo en orden!", font_size="20px", font_weight="700", color=COLOR_TEXT),
            rx.text(
                "No hay movimientos que coincidan con este filtro. "
                "¡Registra uno y empieza a organizar tus finanzas!",
                font_size="14px", color=COLOR_TEXT_MUTED, text_align="center", max_width="360px",
            ),
            rx.button(
                "+ Agregar movimiento",
                on_click=MovimientoState.ir_al_formulario,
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


def lista_movimientos():
    return rx.box(
        rx.text("Todos los movimientos", font_size="18px", font_weight="700", color=COLOR_TEXT, mb="16px"),
        rx.cond(
            MovimientoState.hay_movimientos_filtrados,
            rx.box(
                rx.foreach(
                    MovimientoState.movimientos_filtrados,
                    lambda m: item_movimiento(m),
                ),
                bg=COLOR_CARD, border=f"1px solid {COLOR_BORDER}",
                border_radius="12px", padding="4px 20px",
            ),
            estado_vacio(),
        ),
    )


def cargar_mas_button():
    return rx.cond(
        MovimientoState.tiene_mas_filtrados,
        rx.center(
            rx.cond(
                MovimientoState.cargando_mas,
                rx.button(
                    rx.spinner(color="white", thickness=2),
                    "  Cargando...",
                    height="44px", font_size="14px", font_weight="600",
                    border_radius="10px", bg=COLOR_PRIMARY, color="white", opacity=0.7,
                    cursor="not-allowed", disabled=True, aria_label="Cargando más movimientos",
                ),
                rx.button(
                    "Cargar más",
                    on_click=MovimientoState.cargar_mas_filtrados,
                    height="44px", font_size="14px", font_weight="600",
                    border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                    border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                    _hover={"bg": COLOR_BORDER}, aria_label="Cargar más movimientos",
                ),
            ),
            mt="16px",
        ),
    )


def detalle_fila(label, children):
    return rx.flex(
        rx.text(label, font_size="13px", font_weight="600", color=COLOR_TEXT_MUTED, width="130px"),
        rx.box(children, flex="1"),
        direction="row", align="center", width="100%", gap="3",
        padding="10px 0",
        border_bottom=f"1px solid {COLOR_BORDER}",
    )


def detalle_dialog():
    return rx.cond(
        MovimientoState.mostrar_detalle,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.flex(
                        rx.text("Detalle del movimiento", font_size="20px", font_weight="700", color=COLOR_TEXT, flex="1"),
                        rx.text("✕", font_size="18px", color=COLOR_TEXT_MUTED, cursor="pointer",
                                on_click=MovimientoState.cerrar_detalle, aria_label="Cerrar detalle"),
                        direction="row", align="center", width="100%",
                    ),
                    rx.flex(
                        rx.text(MovimientoState.detalle_actual["categoria_icono"], font_size="36px"),
                        rx.text(
                            rx.cond(
                                MovimientoState.detalle_actual["tipo"] == "gasto",
                                "Gasto",
                                "Ingreso",
                            ),
                            font_size="16px", font_weight="700",
                            color=rx.cond(
                                MovimientoState.detalle_actual["tipo"] == "gasto",
                                COLOR_ERROR,
                                COLOR_SECONDARY,
                            ),
                        ),
                        direction="row", align="center", gap="3",
                        padding="8px 0",
                    ),
                    detalle_fila(
                        "Monto",
                        rx.text(
                            rx.cond(
                                MovimientoState.detalle_actual["tipo"] == "gasto",
                                f"-S/ {MovimientoState.detalle_actual['monto']:,.2f}",
                                f"+S/ {MovimientoState.detalle_actual['monto']:,.2f}",
                            ),
                            font_size="18px", font_weight="700",
                            color=rx.cond(
                                MovimientoState.detalle_actual["tipo"] == "gasto",
                                COLOR_ERROR,
                                COLOR_SECONDARY,
                            ),
                        ),
                    ),
                    detalle_fila(
                        "Fecha",
                        rx.text(MovimientoState.detalle_actual["fecha"], font_size="14px", color=COLOR_TEXT),
                    ),
                    rx.cond(
                        MovimientoState.detalle_actual["tipo"] == "gasto",
                        detalle_fila(
                            "Categoría",
                            rx.text(
                                rx.cond(
                                    MovimientoState.detalle_actual["categoria_nombre"] != "",
                                    MovimientoState.detalle_actual["categoria_nombre"],
                                    "Sin categoría",
                                ),
                                font_size="14px", color=COLOR_TEXT,
                            ),
                        ),
                    ),
                    detalle_fila(
                        "Concepto",
                        rx.text(
                            rx.cond(
                                MovimientoState.detalle_actual["concepto"] != "",
                                MovimientoState.detalle_actual["concepto"],
                                "—",
                            ),
                            font_size="14px", color=COLOR_TEXT,
                        ),
                    ),
                    rx.cond(
                        MovimientoState.detalle_actual["es_recurrente"],
                        detalle_fila(
                            "Recurrente",
                            rx.text("\U0001f501 Ingreso recurrente", font_size="14px", color=COLOR_SECONDARY),
                        ),
                    ),
                    rx.button(
                        "\U0001f5d1\ufe0f  Eliminar",
                        on_click=MovimientoState.pedir_eliminacion(MovimientoState.detalle_actual["id"]),
                        width="100%", height="44px", font_size="14px", font_weight="600",
                        border_radius="10px", bg=COLOR_BG, color=COLOR_ERROR,
                        border=f"1px solid {COLOR_ERROR}", cursor="pointer",
                        _hover={"bg": f"{COLOR_ERROR}10"}, aria_label="Eliminar movimiento",
                        mt="8px",
                    ),
                    spacing="3", width="100%", align="stretch",
                ),
                bg=COLOR_CARD, border_radius="16px", padding="28px",
                width="100%", max_width="440px", box_shadow="0 20px 60px rgba(0,0,0,0.15)",
            ),
            position="fixed", top="0", left="0", width="100vw", height="100vh",
            bg="rgba(0,0,0,0.4)", display="flex", align_items="center",
            justify_content="center", z_index="1000",
        ),
    )


def editar_confirmacion_dialog():
    return rx.cond(
        MovimientoState.mostrar_confirmar_cancelar,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.text("\u270f\ufe0f", font_size="40px"),
                    rx.text("Descartar cambios", font_size="20px", font_weight="700", color=COLOR_TEXT),
                    rx.text(
                        "Tienes cambios sin guardar. ¿Quieres descartarlos y salir de la edición?",
                        font_size="14px", color=COLOR_TEXT_MUTED, text_align="center",
                    ),
                    rx.flex(
                        rx.button("Seguir editando",
                            on_click=MovimientoState.cancelar_confirmacion,
                            width="50%", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                            border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                            _hover={"bg": COLOR_BORDER}, aria_label="Seguir editando",
                        ),
                        rx.button("Descartar cambios",
                            on_click=MovimientoState.cancelar_edicion,
                            width="50%", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_ERROR, color="white",
                            border="none", cursor="pointer",
                            _hover={"opacity": 0.9}, aria_label="Descartar cambios",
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


def eliminar_confirmacion_dialog():
    return rx.cond(
        MovimientoState.mostrar_confirmar_eliminar,
        rx.box(
            rx.box(
                rx.vstack(
                    rx.text("\U0001f5d1\ufe0f", font_size="40px"),
                    rx.text("Eliminar movimiento", font_size="20px", font_weight="700", color=COLOR_TEXT),
                    rx.flex(
                        rx.text(
                            rx.cond(
                                MovimientoState.eliminar_actual["tipo"] == "gasto",
                                "Gasto",
                                "Ingreso",
                            ),
                            font_size="13px", font_weight="700",
                            color=rx.cond(
                                MovimientoState.eliminar_actual["tipo"] == "gasto",
                                COLOR_ERROR,
                                COLOR_SECONDARY,
                            ),
                        ),
                        rx.text(
                            rx.cond(
                                MovimientoState.eliminar_actual["tipo"] == "gasto",
                                f"-S/ {MovimientoState.eliminar_actual['monto']:,.2f}",
                                f"+S/ {MovimientoState.eliminar_actual['monto']:,.2f}",
                            ),
                            font_size="16px", font_weight="700", color=COLOR_TEXT,
                        ),
                        rx.text(
                            f"• {MovimientoState.eliminar_actual['fecha']}",
                            font_size="13px", color=COLOR_TEXT_MUTED,
                        ),
                        direction="row", align="center", gap="2",
                    ),
                    rx.text(
                        rx.cond(
                            MovimientoState.eliminar_actual["concepto"] != "",
                            MovimientoState.eliminar_actual["concepto"],
                            "—",
                        ),
                        font_size="14px", color=COLOR_TEXT_MUTED, text_align="center",
                    ),
                    rx.text(
                        "\u26a0\ufe0f  Esta acción no se puede deshacer.",
                        font_size="13px", color="#D97706", text_align="center",
                    ),
                    rx.flex(
                        rx.button("Cancelar",
                            on_click=MovimientoState.cancelar_eliminacion,
                            width="50%", height="44px", font_size="14px", font_weight="600",
                            border_radius="10px", bg=COLOR_BG, color=COLOR_TEXT,
                            border=f"1px solid {COLOR_BORDER}", cursor="pointer",
                            _hover={"bg": COLOR_BORDER}, aria_label="Cancelar eliminación",
                        ),
                        rx.cond(
                            MovimientoState.loading,
                            rx.button(
                                rx.spinner(color="white", thickness=2),
                                "  Eliminando...",
                                width="50%", height="44px", font_size="14px", font_weight="600",
                                border_radius="10px", bg=COLOR_ERROR, color="white", opacity=0.7,
                                cursor="not-allowed", disabled=True, aria_label="Eliminando movimiento",
                            ),
                            rx.button("Eliminar",
                                on_click=MovimientoState.confirmar_eliminacion,
                                width="50%", height="44px", font_size="14px", font_weight="600",
                                border_radius="10px", bg=COLOR_ERROR, color="white",
                                border="none", cursor="pointer",
                                _hover={"opacity": 0.9}, aria_label="Confirmar eliminación",
                            ),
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
            detalle_dialog(),
            editar_confirmacion_dialog(),
            eliminar_confirmacion_dialog(),
            rx.box(
                rx.vstack(
                    rx.text("Movimientos", font_size="24px", font_weight="700", color=COLOR_TEXT),
                    rx.text("Registra y administra tus gastos e ingresos", font_size="14px", color=COLOR_TEXT_MUTED, mb="8px"),
                    formulario(),
                    filtros_bar(),
                    totales_filtrados(),
                    lista_movimientos(),
                    cargar_mas_button(),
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
