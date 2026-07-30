import reflex as rx

from gestor_gastos.states.login import LoginState


def index() -> rx.Component:
    return rx.center(
        rx.vstack(
            rx.text("Redirigiendo...", font_size="16px", color="gray"),
            align="center",
        ),
        width="100%",
        height="100vh",
        on_mount=LoginState.handle_index,
    )
