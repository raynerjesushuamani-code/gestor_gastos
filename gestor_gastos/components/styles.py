import reflex as rx


COLOR_PRIMARY = "#2563EB"
COLOR_PRIMARY_HOVER = "#1D4ED8"
COLOR_SECONDARY = "#059669"
COLOR_ERROR = "#DC2626"
COLOR_BG = "#F8FAFC"
COLOR_CARD = "#FFFFFF"
COLOR_TEXT = "#1E293B"
COLOR_TEXT_MUTED = "#64748B"
COLOR_BORDER = "#E2E8F0"
COLOR_INPUT_BG = "#F1F5F9"


def card_container(*children, **props):
    return rx.box(
        *children,
        bg=COLOR_CARD,
        border_radius="16px",
        box_shadow="0 4px 24px rgba(0,0,0,0.06)",
        padding="2.5rem",
        width="100%",
        max_width="420px",
        **props,
    )
