# base de datos
## importante
- los modelos van en `src/models`
- cada modelo ensu propio archivo 
- usa modelos refles
- no uses sql directo usa el orm de reflex
  ## 2. MODELO LÓGICO

### TABLA 1: USUARIOS (usuarios)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_usuario** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único del usuario |
| **email** | VARCHAR(100) | UNIQUE NOT NULL | Correo electrónico del usuario |
| **password_hash** | VARCHAR(255) | NOT NULL | Hash de la contraseña (bcrypt) |
| **fecha_registro** | DATETIME | DEFAULT CURRENT_TIMESTAMP | Fecha de creación de la cuenta |
| **idioma** | VARCHAR(2) | DEFAULT 'es' | Idioma preferido (es, en, fr) |
| **moneda_default** | VARCHAR(3) | DEFAULT 'EUR' | Moneda por defecto (EUR, USD, PEN) |
| **formato_fecha** | VARCHAR(10) | DEFAULT 'DD/MM/YYYY' | Formato de fecha preferido |
| **hora_resumen_diario** | TIME | DEFAULT '08:00:00' | Hora para el resumen diario |
| **activo** | BOOLEAN | DEFAULT TRUE | Indica si la cuenta está activa |
| **fecha_baja** | DATETIME | NULL | Fecha de eliminación (período de gracia) |

---

### TABLA 2: CATEGORIAS (categorías - FIJAS)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_categoria** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único |
| **nombre** | VARCHAR(50) | UNIQUE NOT NULL | Nombre de la categoría |
| **icono** | VARCHAR(50) | NULL | Ícono emoji o nombre de icono |
| **color** | VARCHAR(7) | DEFAULT '#4CAF50' | Código de color hexadecimal |
| **es_ingreso** | BOOLEAN | DEFAULT FALSE | TRUE si solo aplica a ingresos |
| **orden** | INTEGER | DEFAULT 999 | Orden de visualización |

**Categorías predefinidas:**
Alimentación, Transporte, Vivienda, Servicios, Salud, Educación, Ocio, Ropa, Tecnología, Hogar, Seguros, Impuestos, Regalos, Mascotas, Viajes, Otros.

---

### TABLA 3: MOVIMIENTOS (movimientos)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_movimiento** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único |
| **id_usuario** | INTEGER | FOREIGN KEY NOT NULL | Usuario propietario |
| **tipo** | ENUM('gasto','ingreso') | NOT NULL | Tipo de movimiento |
| **monto** | DECIMAL(12,2) | NOT NULL CHECK (monto > 0) | Monto del movimiento |
| **id_categoria** | INTEGER | FOREIGN KEY NULL | Categoría (solo para gastos) |
| **concepto** | VARCHAR(300) | NULL | Concepto o descripción |
| **fecha** | DATE | NOT NULL | Fecha del movimiento |
| **es_recurrente** | BOOLEAN | DEFAULT FALSE | Indica si es recurrente |
| **id_recurrencia** | INTEGER | FOREIGN KEY NULL | ID del grupo de recurrencia |
| **fecha_creacion** | DATETIME | DEFAULT CURRENT_TIMESTAMP | Fecha de registro |
| **fecha_actualizacion** | DATETIME | NULL ON UPDATE | Última fecha de modificación |

**Restricciones:**
- CHECK: Si tipo = 'gasto', id_categoria NO puede ser NULL
- CHECK: Si tipo = 'ingreso', id_categoria debe ser NULL

---

### TABLA 4: PRESUPUESTOS (presupuestos)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_presupuesto** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único |
| **id_usuario** | INTEGER | FOREIGN KEY NOT NULL | Usuario propietario |
| **id_categoria** | INTEGER | FOREIGN KEY NOT NULL | Categoría del presupuesto |
| **limite_mensual** | DECIMAL(12,2) | NOT NULL CHECK (limite > 0) | Límite de gasto mensual |
| **mes** | INTEGER | NOT NULL CHECK (1-12) | Mes del presupuesto |
| **año** | INTEGER | NOT NULL CHECK (año ≥ 2000) | Año del presupuesto |
| **activo** | BOOLEAN | DEFAULT TRUE | Si está activo o archivado |
| **fecha_creacion** | DATETIME | DEFAULT CURRENT_TIMESTAMP | Fecha de creación |

**Unicidad:** (id_usuario, id_categoria, mes, año)

---

### TABLA 5: DEUDAS (deudas)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_deuda** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único |
| **id_usuario** | INTEGER | FOREIGN KEY NOT NULL | Usuario propietario |
| **tipo** | ENUM('debo','me_deben') | NOT NULL | Tipo de deuda |
| **persona** | VARCHAR(100) | NOT NULL | Nombre de la persona involucrada |
| **monto** | DECIMAL(12,2) | NOT NULL CHECK (monto > 0) | Monto de la deuda |
| **fecha_limite** | DATE | NOT NULL | Fecha límite de pago |
| **descripcion** | VARCHAR(300) | NULL | Descripción adicional |
| **estado** | ENUM('pendiente','pagada') | DEFAULT 'pendiente' | Estado de la deuda |
| **fecha_pago** | DATE | NULL | Fecha en que se pagó/cobró |
| **fecha_creacion** | DATETIME | DEFAULT CURRENT_TIMESTAMP | Fecha de registro |
| **fecha_actualizacion** | DATETIME | NULL ON UPDATE | Última modificación |

**Restricción:** CHECK: Si estado = 'pagada', fecha_pago NO puede ser NULL

---

### TABLA 6: ALERTAS (alertas)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_alerta** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único |
| **id_usuario** | INTEGER | FOREIGN KEY NOT NULL | Usuario destinatario |
| **tipo** | ENUM('exceso_presupuesto', 'proximidad_presupuesto', 'deuda_vencida', 'resumen_diario') | NOT NULL | Tipo de alerta |
| **mensaje** | TEXT | NOT NULL | Contenido de la alerta |
| **fecha_generacion** | DATETIME | DEFAULT CURRENT_TIMESTAMP | Fecha de generación |
| **fecha_envio** | DATETIME | NULL | Fecha de envío de notificación |
| **leida** | BOOLEAN | DEFAULT FALSE | Si el usuario ya la vio |
| **fecha_lectura** | DATETIME | NULL | Fecha en que fue leída |
| **id_referencia** | INTEGER | NULL | ID del elemento relacionado |

---

### TABLA 7: RECURRENCIAS (recurrencias)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_recurrencia** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único |
| **id_usuario** | INTEGER | FOREIGN KEY NOT NULL | Usuario propietario |
| **tipo** | ENUM('ingreso') | NOT NULL | Solo ingresos por ahora |
| **concepto** | VARCHAR(300) | NOT NULL | Concepto del ingreso recurrente |
| **monto** | DECIMAL(12,2) | NOT NULL CHECK (monto > 0) | Monto fijo |
| **fecha_inicio** | DATE | NOT NULL | Desde cuándo es recurrente |
| **fecha_fin** | DATE | NULL | Si tiene fecha de fin |
| **dia_mes** | INT | DEFAULT 1 | Día del mes en que se genera (1-31) |
| **activo** | BOOLEAN | DEFAULT TRUE | Si está activo o pausado |
| **ultima_generacion** | DATE | NULL | Última fecha en que se generó |
| **fecha_creacion** | DATETIME | DEFAULT CURRENT_TIMESTAMP | Fecha de registro |

---

### TABLA 8: IMAGENES (imágenes de tickets)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_imagen** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único |
| **id_movimiento** | INTEGER | FOREIGN KEY NOT NULL | Movimiento asociado |
| **url** | VARCHAR(500) | NOT NULL | URL o ruta de la imagen |
| **nombre_archivo** | VARCHAR(255) | NULL | Nombre original del archivo |
| **tamanio_bytes** | INTEGER | NULL | Tamaño en bytes |
| **fecha_subida** | DATETIME | DEFAULT CURRENT_TIMESTAMP | Fecha de subida |
| **orden** | INTEGER | DEFAULT 0 | Orden de visualización |

---

### TABLA 9: CONFIGURACION_USUARIO (configuración)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_config** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único |
| **id_usuario** | INTEGER | FOREIGN KEY UNIQUE NOT NULL | Usuario (relación 1:1) |
| **moneda** | VARCHAR(3) | DEFAULT 'EUR' | Moneda preferida |
| **idioma** | VARCHAR(2) | DEFAULT 'es' | Idioma preferido |
| **formato_fecha** | VARCHAR(10) | DEFAULT 'DD/MM/YYYY' | Formato de fecha |
| **notificaciones_activas** | BOOLEAN | DEFAULT TRUE | Habilita notificaciones |
| **hora_resumen** | TIME | DEFAULT '08:00:00' | Hora del resumen diario |
| **recibir_resumen_diario** | BOOLEAN | DEFAULT TRUE | Activa resumen diario |
| **token_push** | VARCHAR(255) | NULL | Token para notificaciones push |
| **plataforma** | ENUM('android','ios','web') | NULL | Dispositivo usado |

---

### TABLA 10: LOG_ACTIVIDAD (auditoría)

| Atributo | Tipo | Restricción | Descripción |
|----------|------|-------------|-------------|
| **id_log** | INTEGER | PRIMARY KEY AUTO_INCREMENT | Identificador único |
| **id_usuario** | INTEGER | FOREIGN KEY NOT NULL | Usuario que realizó la acción |
| **accion** | ENUM('crear','editar','eliminar','login','logout') | NOT NULL | Tipo de acción |
| **tabla_afectada** | VARCHAR(50) | NULL | Tabla modificada |
| **id_registro** | INTEGER | NULL | ID del registro afectado |
| **datos_previos** | JSON | NULL | Datos antes del cambio |
| **datos_nuevos** | JSON | NULL | Datos después del cambio |
| **fecha** | DATETIME | DEFAULT CURRENT_TIMESTAMP | Fecha/hora de la acción |
| **ip** | VARCHAR(45) | NULL | Dirección IP del usuario |

---