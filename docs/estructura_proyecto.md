# Skills - Gestor de Gastos

## Skill: Inicializar el proyecto Reflex
```json
{
  "name": "inicializar-reflex",
  "description": "Inicializa el proyecto Reflex con SQLite, instala dependencias y prepara la estructura base"
}
```
Comando: `reflex init`

## Skill: Ejecutar la aplicación
```json
{
  "name": "ejecutar-app",
  "description": "Ejecuta la aplicación Reflex en modo desarrollo"
}
```
Comando: `reflex run`

## Skill: Ejecutar en modo dev (con recarga automática)
```json
{
  "name": "ejecutar-dev",
  "description": "Ejecuta la aplicación Reflex en modo desarrollo con recarga automática en cada cambio"
}
```
Comando: `reflex run --loglevel debug`

## Skill: Crear migraciones de base de datos SQLite
```json
{
  "name": "migrar-db",
  "description": "Crea y aplica migraciones para la base de datos SQLite usando Alembic"
}
```
Comandos:
```bash
alembic init alembic
alembic revision --autogenerate -m "mensaje"
alembic upgrade head
```

## Skill: Agregar un modelo SQLite con Reflex
```json
{
  "name": "modelo-sqlite",
  "description": "Crea un modelo SQLAlchemy/SQLite para persistir datos en Reflex"
}
```
Ejemplo de modelo:
```python
import reflex as rx
import sqlalchemy as sa

class Gasto(rx.Model, table=True):
    __tablename__ = "gastos"
    id: int = sa.Column(sa.Integer, primary_key=True)
    categoria: str
    monto: float
    descripcion: str
    fecha: str
```

## Skill: Crear componentes de UI con colores claros
```json
{
  "name": "ui-claro",
  "description": "Crea componentes de interfaz con paleta de colores claros y estilo mobile-first"
}
```
Paleta recomendada:
```python
# assets/styles.py
import reflex as rx

styles = {
    "bg_primary": "#F8F9FA",       # blanco hueso
    "bg_secondary": "#E9ECEF",     # gris claro
    "accent": "#4A90D9",           # azul suave
    "text_primary": "#212529",     # casi negro
    "text_secondary": "#6C757D",   # gris medio
    "success": "#28A745",          # verde
    "danger": "#DC3545",           # rojo
    "warning": "#FFC107",          # amarillo
}
```

## Skill: Adaptar la app para móvil
```json
{
  "name": "responsive-mobile",
  "description": "Configura la aplicación Reflex para verse bien en dispositivos móviles"
}
```
Ejemplo:
```python
rx.container(
    rx.vstack(...),
    width="100%",
    max_width="480px",      # ancho de móvil
    padding="1em",
    center_content=True,
)
```

## Skill: Commit y push a GitHub
```json
{
  "name": "git-commit-push",
  "description": "Realiza commit y push de los cambios al repositorio remoto"
}
```
Comandos:
```bash
git add .
git commit -m "mensaje descriptivo"
git push origin main
```

## Skill: Ver estado del repositorio
```json
{
  "name": "git-status",
  "description": "Muestra el estado actual del repositorio Git"
}
```
Comando: `git status`

## Skill: Crear un state manager en Reflex
```json
{
  "name": "state-manager",
  "description": "Crea el estado global de la app con rx.State para manejar gastos"
}
```
Ejemplo:
```python
class State(rx.State):
    gastos: list[dict] = []
    total: float = 0.0

    def agregar_gasto(self, categoria, monto, descripcion):
        with rx.session() as session:
            gasto = Gasto(categoria=categoria, monto=monto, descripcion=descripcion)
            session.add(gasto)
            session.commit()
        self.cargar_gastos()

    def cargar_gastos(self):
        with rx.session() as session:
            self.gastos = session.exec(Gasto.select()).all()
            self.total = sum(g.monto for g in self.gastos)
```

## Skill: Crear página de ingreso de gastos
```json
{
  "name": "pagina-ingreso",
  "description": "Crea la página principal con formulario para registrar un nuevo gasto"
}
```

## Skill: Crear página de historial
```json
{
  "name": "pagina-historial",
  "description": "Crea la página que muestra el historial completo de gastos con filtros"
}
```

## Skill: Crear página de resumen/estadísticas
```json
{
  "name": "pagina-resumen",
  "description": "Crea la página con gráficos y totales por categoría"
}
```
Usa `rx.recharts` para gráficos:
```python
rx.recharts.bar_chart(
    rx.recharts.bar(data_key="monto", fill=styles["accent"]),
    data=data_por_categoria,
)
```

## Skill: Ejecutar pruebas unitarias
```json
{
  "name": "ejecutar-tests",
  "description": "Ejecuta las pruebas unitarias del proyecto con pytest"
}
```
Comando: `pytest -v`

## Skill: Verificar sintaxis del proyecto
```json
{
  "name": "verificar-sintaxis",
  "description": "Verifica que no haya errores de sintaxis en el código Python"
}
```
Comando: `python -m py_compile src/main.py`

## Skill: Listar archivos del proyecto
```json
{
  "name": "listar-archivos",
  "description": "Muestra la estructura completa del proyecto"
}
```
Comando: `ls -la`

## Skill: Instalar dependencias
```json
{
  "name": "instalar-dependencias",
  "description": "Instala todas las dependencias necesarias para el proyecto"
}
```
Comandos:
```bash
pip install reflex sqlalchemy alembic python-dateutil
```

## Skill: Crear entorno virtual
```json
{
  "name": "crear-venv",
  "description": "Crea y activa un entorno virtual de Python"
}
```
Comandos:
```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows
```

## Skill: Construir versión producción
```json
{
  "name": "build-produccion",
  "description": "Construye la aplicación Reflex para producción (estática)"
}
```
Comando: `reflex export --frontend-only`
