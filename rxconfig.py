import reflex as rx
from reflex.plugins import RadixThemesPlugin
from reflex_base.plugins.sitemap import SitemapPlugin

config = rx.Config(
    app_name="gestor_gastos",
    app_module_import="gestor_gastos.main",
    db_url="sqlite:///db/gestor_gastos.db",
    plugins=[RadixThemesPlugin()],
    disable_plugins=[SitemapPlugin],
)
