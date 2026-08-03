import reflex as rx

from gestor_gastos.models.usuario import Usuario
from gestor_gastos.models.categoria import Categoria
from gestor_gastos.models.movimiento import Movimiento
from gestor_gastos.models.presupuesto import Presupuesto
from gestor_gastos.models.deuda import Deuda
from gestor_gastos.models.alerta import Alerta
from gestor_gastos.models.recurrencia import Recurrencia
from gestor_gastos.models.imagen import Imagen
from gestor_gastos.models.configuracion_usuario import ConfiguracionUsuario
from gestor_gastos.models.log_actividad import LogActividad

from gestor_gastos.pages.registro import registro
from gestor_gastos.pages.login import login
from gestor_gastos.pages.dashboard import dashboard
from gestor_gastos.pages.index import index
from gestor_gastos.pages.recuperar import recuperar
from gestor_gastos.pages.restablecer import restablecer
from gestor_gastos.pages.ajustes import ajustes
from gestor_gastos.pages.movimientos import movimientos
from gestor_gastos.pages.categorias import categorias
from gestor_gastos.states.login import LoginState
from gestor_gastos.states.ajustes import AjustesState
from gestor_gastos.states.movimientos import MovimientoState, tarea_ingresos_recurrentes
from gestor_gastos.states.categorias import CategoriasState


app = rx.App()
app.register_lifespan_task(tarea_ingresos_recurrentes)
app.add_page(index, route="/", title="Gestor de Gastos")
app.add_page(registro, route="/registro", title="Registro - Gestor de Gastos")
app.add_page(login, route="/login", title="Iniciar sesión - Gestor de Gastos")
app.add_page(dashboard, route="/dashboard", title="Dashboard - Gestor de Gastos", on_load=LoginState.check_auth)
app.add_page(recuperar, route="/recuperar", title="Recuperar contraseña - Gestor de Gastos")
app.add_page(restablecer, route="/restablecer", title="Restablecer contraseña - Gestor de Gastos")
app.add_page(ajustes, route="/ajustes", title="Ajustes - Gestor de Gastos", on_load=LoginState.check_auth)
app.add_page(movimientos, route="/movimientos", title="Movimientos - Gestor de Gastos", on_load=[LoginState.check_auth, MovimientoState.load])
app.add_page(categorias, route="/categorias", title="Detalle por categoría - Gestor de Gastos", on_load=[LoginState.check_auth, CategoriasState.load])
