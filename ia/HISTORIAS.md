Aquí tienes tus historias de usuario transformadas al nuevo formato:

---

## Historia 1: Registro de usuario
***Como***: Persona que quiere controlar sus finanzas
***Quiero***: Crear una cuenta con mi correo y contraseña
***Para***: Acceder a la app de forma segura y tener mis datos privados

// Descripción de la historia: El usuario necesita una pantalla de registro donde pueda ingresar su email, contraseña y confirmación de contraseña para crear una cuenta nueva en el sistema de control de finanzas personales.

### Tareas pendientes
- [x] Diseñar y desarrollar la pantalla de registro con los campos Email, Contraseña, Confirmar contraseña, botón "Registrarse" y enlace "¿Ya tienes cuenta? Inicia sesión"
- [x] Implementar validación de email con formato válido y mensaje de error correspondiente
- [x] Implementar validación de contraseña (mínimo 8 caracteres, 1 mayúscula, 1 minúscula, 1 número) con mensaje de error
- [x] Implementar validación de coincidencia entre contraseña y confirmación de contraseña
- [x] Implementar verificación de email único en base de datos con mensaje y botón de redirección al login
- [x] Desarrollar flujo de registro exitoso con mensaje de confirmación y redirección automática al login
- [x] Implementar desactivación del botón "Registrarse" con spinner de carga durante el envío
- [x] Implementar manejo de errores de red con mensaje y botón "Reintentar"
- [x] Configurar almacenamiento seguro de contraseñas con hash (bcrypt)
- [x] Asegurar accesibilidad: etiquetas label, soporte para lector de pantalla y tamaño de texto mínimo 16px

***Estado***: Completa

---

## Historia 2: Inicio de sesión
***Como***: Usuario registrado
***Quiero***: Iniciar sesión con mi email y contraseña
***Para***: Acceder a mi panel de control y gestionar mis finanzas

// Descripción de la historia: El usuario registrado necesita autenticarse en la aplicación mediante sus credenciales para acceder a su información financiera personal.

### Tareas pendientes
- [x] Diseñar y desarrollar la pantalla de login con campos Email, Contraseña (con opción Mostrar/Ocultar), botón "Iniciar sesión", enlaces "¿Olvidaste tu contraseña?" y "Registrarse"
- [x] Implementar validación de campos vacíos con desactivación del botón y bordes rojos en campos
- [x] Implementar mensaje genérico de credenciales incorrectas sin especificar cuál falló
- [x] Desarrollar redirección al Dashboard con saludo personalizado tras login exitoso
- [x] Implementar persistencia de sesión hasta cierre explícito por parte del usuario
- [x] Implementar bloqueo tras 5 intentos fallidos con mensaje de espera de 5 minutos
- [x] Desarrollar estado de carga "Verificando..." con spinner y desactivación del botón
- [x] Implementar detección de falta de conexión a internet con mensaje correspondiente
- [x] Asegurar mantenimiento de sesión al rotar pantalla o pasar app a segundo plano
- [ ] Configurar almacenamiento seguro de tokens (SharedPreferences encriptado o Keychain)

***Estado***: En progreso

---

## Historia 3: Cierre de sesión
***Como***: Usuario autenticado
***Quiero***: Cerrar mi sesión de forma segura
***Para***: Asegurar que nadie más pueda acceder a mis datos cuando entrego el dispositivo

// Descripción de la historia: El usuario autenticado necesita una opción para cerrar su sesión de manera segura, eliminando todos los datos sensibles locales y redirigiéndolo a la pantalla de login.

### Tareas pendientes
- [x] Agregar opción "Cerrar sesión" con ícono de salida en menú lateral o Ajustes
- [x] Implementar diálogo de confirmación con botones "Cancelar" y "Cerrar sesión"
- [x] Desarrollar eliminación del token local, limpieza de caché y redirección al login al confirmar
- [x] Implementar cierre del diálogo y permanencia en pantalla actual al cancelar
- [x] Asegurar eliminación de datos locales sensibles (movimientos, presupuestos, etc.) al cerrar sesión
- [x] Implementar mensaje toast/snackbar "Sesión cerrada correctamente"
- [x] Configurar redirección automática al login si se intenta acceder a pantallas tras cerrar sesión
- [x] Implementar cierre forzado automático con mensaje cuando el token expira o es inválido

***Estado***: Completa

---

## Historia 4: Recuperación de contraseña
***Como***: Usuario que olvidó su contraseña
***Quiero***: Recibir un enlace en mi correo para restablecer mi contraseña
***Para***: Poder acceder a mi cuenta sin perder mis datos

// Descripción de la historia: El usuario que olvidó su contraseña necesita solicitar un enlace de recuperación mediante su email para restablecer su contraseña de forma segura.

### Tareas pendientes
- [x] Crear pantalla de recuperación accesible desde "¿Olvidaste tu contraseña?" con campo Email, botón "Enviar enlace" y enlace "Volver al inicio de sesión"
- [x] Implementar validación de formato de email con mensaje de error
- [x] Desarrollar mensaje unificado de éxito que no revele si el email está registrado o no
- [x] Implementar generación de token único con hash y expiración de 1 hora, almacenamiento en BD y envío de correo con enlace
- [x] Implementar desactivación del botón "Enviar enlace" por 60 segundos tras cada envío
- [x] Desarrollar validación de token inválido o expirado con mensaje correspondiente
- [x] Crear pantalla de restablecimiento con campos Nueva contraseña, Confirmar contraseña y botón "Guardar nueva contraseña"
- [x] Implementar validación de nueva contraseña con mismas reglas que el registro
- [x] Desarrollar mensaje de éxito y redirección al login tras actualizar contraseña

***Estado***: Completa

---

## Historia 5: Eliminación de cuenta
***Como***: Usuario que quiere borrar sus datos
***Quiero***: Eliminar mi cuenta y todos mis datos asociados
***Para***: Ejercer mi derecho al olvido (GDPR) o empezar de cero

// Descripción de la historia: El usuario necesita una opción para eliminar permanentemente su cuenta y todos sus datos, con un período de gracia de 30 días para poder revertir la acción.

### Tareas pendientes
- [x] Ubicar opción "Eliminar cuenta" en Ajustes → Privacidad con identificación clara
- [x] Desarrollar pantalla de advertencia con texto de irreversibilidad y listado de datos a eliminar
- [x] Implementar campo de confirmación con contraseña actual para evitar eliminaciones accidentales
- [x] Desarrollar mensaje de error para contraseña incorrecta
- [x] Implementar período de gracia de 30 días con posibilidad de restaurar la cuenta iniciando sesión
- [x] Desarrollar envío de correo de notificación de gracia con fecha de eliminación programada
- [x] Programar eliminación definitiva de todos los datos tras los 30 días de gracia
- [x] Implementar registro anónimo en BD con email (hash), fecha de baja y motivo opcional
- [x] Desarrollar cancelación automática de eliminación al iniciar sesión en período de gracia con correo de confirmación
- [x] Implementar mensaje final "Tu cuenta se eliminará en 30 días. Recibirás un correo de confirmación"

***Estado***: Completa

---

## Historia 6: Registrar un gasto
***Como***: Usuario autenticado
***Quiero***: Registrar un gasto con detalles específicos
***Para***: Llevar un control preciso de mis gastos diarios

// Descripción de la historia: El usuario necesita una interfaz para registrar sus gastos diarios con detalles como monto, categoría, fecha, descripción opcional y foto del ticket.

### Tareas pendientes
- [ ] Diseñar pantalla de registro con campos Monto (obligatorio), Categoría (dropdown obligatorio), Fecha (por defecto hoy), Descripción (opcional, máx 300 caracteres), Foto (opcional), botones "Guardar" y "Cancelar" (falta campo Foto)
- [x] Implementar validación de monto (número positivo mayor a 0) con mensajes de error específicos
- [ ] Configurar símbolo de moneda seleccionada (S/, $, €) con opción de cambio en ajustes (actualmente fijo S/)
- [ ] Cargar categorías fijas en español con íconos asociados (BLOQUEADO: tabla `categorias` vacía, no hay seed)
- [x] Implementar advertencia para fechas futuras con opción de guardar con confirmación
- [ ] Implementar límite de 300 caracteres en descripción con mensaje de error
- [ ] Desarrollar funcionalidad de foto del ticket (cámara o galería) con redimensión a 1024x1024px y formatos JPG/PNG
- [ ] Implementar mensaje de éxito "Gasto registrado correctamente" y redirección a lista de movimientos (falta redirección)
- [x] Desarrollar verificación automática de presupuestos y disparo de alertas tras guardar
- [x] Implementar descarte de datos al pulsar "Cancelar"
- [x] Implementar marcado de campos obligatorios vacíos con borde rojo y mensaje correspondiente
- [ ] Desarrollar guardado local y sincronización automática en modo offline
- [x] Implementar manejo de decimales con punto como separador decimal
- [ ] Asegurar tiempo de respuesta menor a 2 segundos en condiciones normales
- [x] Redactar todos los mensajes en español con tono amigable y no técnico

***Estado***: En progreso

---

## Historia 7: Registrar un ingreso
***Como***: Usuario autenticado
***Quiero***: Registrar un ingreso (sueldo, devolución, etc.)
***Para***: Ver mi saldo real al restar los gastos de mis ingresos

// Descripción de la historia: El usuario necesita registrar sus ingresos para poder calcular su saldo real restando los gastos de sus ingresos totales.

### Tareas pendientes
- [x] Diseñar pantalla de registro con campos Monto (obligatorio), Concepto (obligatorio, máx 300 caracteres), Fecha (por defecto hoy), checkbox "Es recurrente", botón "Guardar"
- [x] Implementar validación de monto (número positivo mayor a 0) con mismos mensajes que gastos
- [x] Implementar validación de concepto obligatorio con mensaje de ejemplo
- [x] Desarrollar funcionalidad de ingreso recurrente que se repita automáticamente el primer día de cada mes (tarea lifespan registrada con `register_lifespan_task`; genera el movimiento el día 1 de cada mes y completa meses perdidos)
- [x] Implementar advertencia para fechas futuras con opción de guardar con confirmación
- [x] Desarrollar mensaje de éxito "Ingreso registrado correctamente" y redirección a movimientos (el formulario y la lista de movimientos están en la misma página; al guardar se muestra el mensaje y la lista se actualiza)
- [x] Implementar descarte de datos al pulsar "Cancelar"
- [x] Implementar mensaje de campos obligatorios vacíos
- [ ] Desarrollar guardado local y sincronización automática en modo offline
- [x] Implementar actualización automática del dashboard (resumen mensual) al guardar
- [ ] Asegurar tiempo de respuesta menor a 2 segundos
- [x] Redactar todos los mensajes en español con tono positivo

***Estado***: En progreso

---

## Historia 8: Ver todos los movimientos
***Como***: Usuario autenticado
***Quiero***: Ver una lista de todos mis gastos e ingresos
***Para***: Tener una visión general de mi historial financiero

// Descripción de la historia: El usuario necesita visualizar todos sus movimientos financieros en una lista organizada con opciones de filtrado y búsqueda.

### Tareas pendientes
- [x] Desarrollar lista principal de movimientos en orden cronológico inverso (más reciente primero, actualmente limitada a 10 recientes)
- [x] Diseñar elemento de lista con fecha, categoría/concepto, monto con signo (+/-) y colores (rojo/verde)
- [ ] Implementar filtros por Mes, Tipo (Todos/Gastos/Ingresos), Categoría y Rango de fechas
- [ ] Configurar filtro por defecto: mes actual con todos los tipos
- [ ] Implementar actualización automática de la lista al cambiar filtros sin recargar página
- [ ] Desarrollar visualización de total filtrado en parte superior con signo correspondiente
- [ ] Implementar scroll infinito cargando de a 20 movimientos cuando hay más de 50
- [ ] Desarrollar campo de búsqueda por texto en descripción o categoría
- [ ] Implementar apertura de detalle completo al tocar un movimiento
- [x] Asegurar tiempo de carga menor a 1 segundo con conexión normal
- [ ] Diseñar estado vacío con mensaje motivacional y botón "+ Agregar"
- [ ] Implementar ordenación por fecha, monto o categoría (por defecto fecha descendente)
- [ ] Desarrollar spinner animado durante la carga
- [ ] Redactar frases de ánimo para estados vacíos

***Estado***: En progreso

---

## Historia 9: Editar un movimiento
***Como***: Usuario autenticado
***Quiero***: Editar un gasto o ingreso que ya registré
***Para***: Corregir errores como montos, categorías o fechas incorrectas

// Descripción de la historia: El usuario necesita poder modificar los datos de un movimiento previamente registrado para corregir errores o actualizar información.

### Tareas pendientes
- [x] Implementar acceso a edición desde detalle o lista mediante ícono de lápiz (✏️)
- [x] Desarrollar pantalla de edición con mismos campos que el registro precargados con datos existentes
- [x] Permitir edición de todos los campos (monto, categoría, fecha, descripción) y "Es recurrente" para ingresos
- [x] Implementar mismas validaciones que al crear (monto > 0, descripción ≤ 300, etc.)
- [x] Desarrollar mensaje de éxito "Movimiento actualizado correctamente" y redirección a lista
- [x] Implementar recálculo automático de presupuestos al editar categoría o monto de gasto
- [ ] Desarrollar guardado de historial de cambios (quién, cuándo, qué cambió) - opcional
- [ ] Implementar cambio de foto del ticket (reemplazar o eliminar)
- [x] Implementar descarte de cambios al pulsar "Cancelar"
- [x] Desarrollar diálogo de confirmación al intentar salir sin guardar
- [ ] Implementar guardado local y sincronización en modo offline
- [x] Asegurar tiempo de respuesta menor a 2 segundos

***Estado***: En progreso

---

**Verificación de H9 (31/07/2026):**
- Implementada la edición en `states/movimientos.py` y `pages/movimientos.py`: ícono ✏️ en cada fila de la lista (con `stop_propagation` para no abrir el detalle), formulario con título "Editar movimiento", campos precargados y botón "Actualizar".
- Refactorizada la validación de `registrar()` en `_validar()` compartida con `actualizar()`; los mensajes de error y el warning de fecha futura son idénticos al crear.
- Al editar un ingreso recurrente se actualiza la recurrencia vinculada (concepto, monto, fecha, activo); al desmarcar "Es recurrente" se desactiva la recurrencia; al marcarlo en un ingreso sin recurrencia se crea una nueva.
- Recálculo de presupuestos al editar un gasto (incluye el caso de cambio de categoría).
- Botón "Cancelar" durante la edición muestra diálogo de confirmación ("¿Descartar cambios?").
- Pruebas funcionales (51/51): carga de formulario para gasto e ingreso, formato de monto, no edita movimientos ajenos, cancelar edición, confirmación de descarte, actualización de monto/fecha/descripción, validaciones (monto inválido, monto ≤ 0, sin categoría), actualización de recurrencia vinculada, desactivación de recurrencia, y registro nuevo sigue funcionando tras el refactor.

---

## Historia 10: Eliminar un movimiento
***Como***: Usuario autenticado
***Quiero***: Eliminar un gasto o ingreso que ya no necesito
***Para***: Mantener mi historial limpio y correcto

// Descripción de la historia: El usuario necesita poder eliminar movimientos de su historial para mantener sus registros financieros actualizados y limpios.

### Tareas pendientes
- [x] Implementar acceso a eliminación desde detalle del movimiento mediante ícono de papelera (🗑️)
- [x] Desarrollar diálogo de confirmación con detalle del movimiento y advertencia de irreversibilidad
- [x] Implementar eliminación del movimiento y mensaje "Movimiento eliminado correctamente"
- [x] Desarrollar recálculo automático del presupuesto de la categoría al eliminar un gasto
- [x] Implementar actualización automática del dashboard (resumen mensual)
- [x] Implementar cancelación de eliminación y retorno al detalle
- [ ] Desarrollar opción de eliminación en lote de múltiples movimientos - opcional
- [ ] Implementar marcado para eliminar y sincronización en modo offline
- [x] Asegurar tiempo de respuesta menor a 1 segundo
- [x] Redactar mensajes claros que eviten eliminaciones accidentales

***Estado***: En progreso

---

**Verificación de H10 (31/07/2026):**
- Implementada la eliminación en `states/movimientos.py` y `pages/movimientos.py`: ícono 🗑️ en cada fila (con `stop_propagation`) y botón "Eliminar" en el diálogo de detalle; ambos abren el diálogo de confirmación con detalle del movimiento (tipo, monto, fecha, concepto) y advertencia "Esta acción no se puede deshacer".
- `confirmar_eliminacion` valida propiedad del movimiento, lo borra, recalcula presupuestos de la categoría (si es gasto), actualiza totales del dashboard, lista filtrada y recientes; si era un ingreso recurrente, la recurrencia se conserva activa.
- Al cancelar se cierra el diálogo de confirmación y se mantiene abierto el detalle (retorno al detalle).
- Pruebas funcionales (28/28): apertura del diálogo con datos correctos, no elimina movimientos ajenos, cancelación, borrado de gasto e ingreso recurrente, conservación de recurrencia, recálculo de totales y saldo del dashboard, error para id inexistente, y `stopPropagation` en el ícono de fila.

**Fix de serialización de vars heredadas (31/07/2026):**
- Bug detectado: `MovimientoState` redeclaraba `loading` y `success_message` (ya declaradas en `LoginState`); en Reflex 0.9.6, una var redeclarada en una subclase no se serializa al frontend. Consecuencia: el spinner de "Guardando..." no aparecía y el toast de éxito (`success_message`) nunca se mostraba en la página de movimientos.
- Fix: eliminadas las redeclaraciones de `loading` y `success_message` en `states/movimientos.py` (se heredan de `LoginState`). Verificado en el bundle compilado: ahora aparecen `loading_rx_state`, `success_message_rx_state` y los 3 spinners ("Guardando...", "Eliminando...", "Cargando...").
- Regresión: H9 (51/51) y H10 (28/28) siguen pasando.

---

## Historia 11: Ver resumen mensual
***Como***: Usuario autenticado
***Quiero***: Ver de un vistazo mis totales del mes
***Para***: Saber rápidamente cuánto he gastado, ingresado y mi saldo

// Descripción de la historia: El usuario necesita un dashboard principal que muestre de forma visual y rápida los totales de gastos, ingresos y saldo del mes seleccionado.

### Tareas pendientes
- [ ] Desarrollar dashboard principal con tarjetas de Total Gastos, Total Ingresos y Saldo (Ingresos - Gastos)
- [ ] Implementar selector de mes con navegación por flechas (< Mes >) y selector de año
- [ ] Diseñar tarjetas visuales con ícono, título, monto grande y colores diferenciados (rojo/verde/azul)
- [ ] Implementar visualización de saldo negativo en rojo con mensaje de advertencia
- [ ] Implementar visualización de saldo positivo en verde con mensaje de felicitación
- [ ] Desarrollar estado vacío con mensaje cuando no hay movimientos
- [ ] Implementar actualización en tiempo real al guardar, editar o eliminar movimientos
- [ ] Asegurar tiempo de carga menor a 1 segundo
- [ ] Agregar botones de acceso rápido: "Agregar gasto", "Agregar ingreso", "Ver todos los movimientos"
- [ ] Desarrollar mensajes motivacionales al alcanzar hitos (ej: ahorro > 20% del mes)

***Estado***: Pendiente

---

## Historia 12: Ver detalle por categoría
***Como***: Usuario autenticado
***Quiero***: Ver mis gastos agrupados por categoría
***Para***: Saber en qué categorías estoy gastando más dinero

// Descripción de la historia: El usuario necesita visualizar sus gastos agrupados por categoría para identificar en qué áreas está gastando más dinero.

### Tareas pendientes
- [ ] Implementar acceso desde dashboard ("Ver por categorías") o desde el menú
- [ ] Desarrollar lista de categorías con nombre, ícono, total gastado y porcentaje del total
- [ ] Implementar ordenamiento de mayor a menor gasto
- [ ] Desarrollar selector de mes con navegación entre meses
- [ ] Ocultar categorías sin gastos en la lista
- [ ] Implementar filtro automático de movimientos al tocar una categoría
- [ ] Desarrollar gráfico de torta con porcentajes - opcional
- [ ] Asegurar tiempo de carga menor a 1 segundo
- [ ] Redactar mensaje amigable cuando no hay gastos en ninguna categoría

***Estado***: Pendiente

---

## Historia 13: Marcar ingreso como recurrente
***Como***: Usuario autenticado
***Quiero***: Programar un ingreso para que se repita automáticamente
***Para***: No tener que registrar mi sueldo o ingresos fijos todos los meses

// Descripción de la historia: El usuario necesita marcar sus ingresos fijos (como sueldo) como recurrentes para que el sistema los registre automáticamente cada mes.

### Tareas pendientes
- [x] Implementar checkbox "Este ingreso se repite cada mes" al registrar o editar un ingreso
- [x] Implementar generación automática del movimiento el día indicado (dia_mes) por mes (día 1 mensual; sin duplicados; backfill de meses perdidos)
- [ ] Implementar gestión de recurrencias activas (pausar/reanudar/eliminar)

***Estado***: En progreso

---

**Nota del Inspector (31/07/2026):**
- Verificadas H2, H3, H4, H6, H7, H8 contra el código y el servidor en ejecución.
- **BLOQUEADOR:** la tabla `categorias` está vacía (no hay proceso de seed). El dropdown de categoría en "Registrar gasto" no tiene opciones, por lo que **no se puede guardar un gasto**. Falta insertar las 16 categorías fijas definidas en `docs/7. bd.md`.
- La tarea de almacenamiento seguro de tokens (H2) y el guardado encriptado quedan pendientes por ser específicas de móvil; la app es web.
- La historia 13 (Marcar ingreso como recurrente) tenía solo una tarea; se completó con las tareas de generación automática mensual y gestión de recurrencias.

**Verificación de H7 (31/07/2026):**
- Revisada la implementación del ingreso recurrente en `states/movimientos.py`: al guardar un ingreso con "Es recurrente" se crea un registro en `recurrencias` (tipo ingreso, `dia_mes=1`, activo, `ultima_generacion`) y se enlaza al movimiento (`movimiento.id_recurrencia`).
- Corregido `generar_ingresos_recurrentes()`: la versión anterior solo generaba el movimiento del mes actual comparando `ultima_generacion` con el mes en curso, por lo que un mes perdido (servidor apagado) se saltaba silenciosamente. La nueva versión avanza mes a mes desde la última generación, genera cada mes vencido (backfill) y no duplica.
- La tarea de fondo se registra en `main.py` con `app.register_lifespan_task(tarea_ingresos_recurrentes)` (Reflex 0.9.6). Verificada en el servidor real: al reiniciar, la tarea generó el movimiento del mes correspondiente para una recurrencia de prueba (luego eliminada).
- Pruebas funcionales (15/15): registro recurrente crea movimiento + recurrencia enlazados, sin duplicados en el mismo mes, genera 1 al llegar el mes siguiente, backfill de meses perdidos, `fecha_fin` pasada detiene la generación, y un ingreso no recurrente no crea recurrencia.
- Pendientes H7 (documentados): modo offline y medición formal del tiempo de respuesta (< 2s).
