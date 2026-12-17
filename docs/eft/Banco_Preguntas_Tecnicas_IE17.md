# Banco de Preguntas Técnicas del Docente (IE17 — 15 % de la Nota Final)

> **Por qué esto es decisivo:** IE17 vale **15 %** de toda la EFT y exige responder **dos preguntas del docente con seguridad, profundidad y claridad**, demostrando dominio conceptual y práctico del proyecto.

---

### Bloque A — Fundamentos NoSQL y Modelado (IE1, IE2, IE3)

**1. ¿Por qué eligieron una base documental (MongoDB) y no una base relacional como PostgreSQL o SQL Server para QuickTrack?**
* **Respuesta:** Porque en logística express el seguimiento de paquetes es un arreglo cronológico variable (`seguimiento.historial[]`) que crece con cada escaneo en terreno. En MongoDB lo guardamos embebido y lo actualizamos con `$push` en una sola escritura sin tablas intermedias ni `JOIN` costosos, y además podemos agregar atributos nuevos (como `fecha_comprometida_sla`) sin ejecutar `ALTER TABLE` bloqueantes. Para analítica multidimensional —donde SQL/tabular sí brilla— desacoplamos la lectura hacia el modelo estrella de Power BI.

**2. ¿Cuál es la principal limitación NoSQL que evidenciaron en los datos reales de QuickTrack?**
* **Respuesta:** La ausencia de integridad referencial automática (`FOREIGN KEY`) y transacciones multi-colección por defecto en el origen de datos. Eso permitió dos anomalías reales que detectamos con `scripts/validar_datos.py`: el **82 %** de las órdenes tiene un estado distinto al de `seguimiento.estado_actual`, y existen **23 órdenes canceladas** que igual poseen valoración. Lo mitigamos en la capa de aplicación mediante `api/main.py` (actualización coordinada en ambas colecciones) y validación `$jsonSchema`.

**3. ¿Cómo aseguraron la seguridad y conexión de MongoDB Atlas?**
* **Respuesta:** Configuramos un usuario dedicado con RBAC (`readWrite` solo en `quicktrack_db`), credenciales fuera del repositorio en `.env` (protegido por `.gitignore` y plantilla `.env.example`), cifrado TLS en tránsito validado con `certifi` (`tlsCAFile=certifi.where()`), `Write Concern: majority` para durabilidad en el Replica Set de 3 nodos y timeout de 5 segundos en `config/database.py`.

---

### Bloque B — Consultas, Índices, CRUD y API (IE4, IE5, IE6, IE7)

**4. ¿Cómo demostraron que sus consultas están realmente optimizadas y no hacen escaneos completos?**
* **Respuesta:** Con `scripts/evaluar_eficiencia.py` ejecutamos `.explain("executionStats")` antes y después de crear nuestros 3 índices (`estado + fecha_envio`, `ruta_id` y `orden_id` único). En la Consulta 1 (órdenes entregadas > \$100.000), el motor pasó de `COLLSCAN` (100 documentos examinados) a `IXSCAN` (**27 documentos examinados**). Además, aplicar proyección selectiva y `limit` redujo los bytes transferidos en **−34 % y −78 %**.

**5. ¿Cómo resolvieron el cruce entre `ordenes_entrega` y `clientes` si los tipos de ID no coincidían?**
* **Respuesta:** En los JSON originales, `clientes._id` es entero (`73`) mientras `ordenes_entrega.cliente_id` es texto (`"cli_73"`). En `scripts/cargar_atlas.py` detectamos el prefijo `"cli_"` durante la ingesta ETL y generamos el campo normalizado entero `cliente_num_id: 73`, lo que habilita el `$lookup` directo sin conversiones costosas en tiempo de consulta.

**6. ¿Qué hace exactamente su operación UPDATE y su operación DELETE?**
* **Respuesta:** `PUT /ordenes/{orden_id}/estado` (y `crud_operations.py`) actualiza atómicamente `estado` con `$set` en `ordenes_entrega` y, en `seguimiento`, actualiza `estado_actual` con `$set` y agrega el nuevo objeto `{estado, fecha}` al arreglo embebido `historial[]` mediante `$push`. Por su parte, `DELETE /ordenes/{orden_id}` ejecuta un borrado en cascada ordenado (`valoraciones` → `seguimiento` → `ordenes_entrega`) para no dejar documentos huérfanos.

**7. ¿Cómo trabajaron las estructuras anidadas (IE7) para llevarlas a Power BI?**
* **Respuesta:** Power BI trabaja sobre tablas planas, no sobre arreglos JSON embebidos. Usamos una tubería de agregación con `$unwind` e `includeArrayIndex: "paso"` sobre `seguimiento.historial[]` (en `extraer_quicktrack.py` y `etl_analitica.py`), desplegando los 100 documentos de seguimiento en **302 filas planas** (`eventos_seguimiento`) y derivando `dias_entrega` con `$arrayElemAt` y diferencia de fechas.

---

### Bloque C — RICE, Transformación, Power BI y Tiempo Real (IE8–IE15)

**8. ¿Por qué aplicaron el modelo RICE y qué atributos descartaron?**
* **Respuesta:** Usamos `scripts/rice_audit.py` con la fórmula `(R × I × C) ÷ E` (con `R` en `[0, 1]`) para separar atributos de valor analítico del ruido operativo. Conservamos los campos con puntaje ≥ 1 (`rutas.zona`, `total`, `estado`, `fecha_envio`, `puntaje`, `historial[]`), dejamos en evaluación `distancia_km` (0,90) y `seguimiento.estado_actual` (0,70 por el 82 % de desfase), y descartamos **PII** como `clientes.correo` y `clientes.nombre` (0,12) y texto libre `valoraciones.comentario` (0,20, reemplazado por el flag booleano `con_retraso`).

**9. ¿Qué rol cumple Azure Data Factory si ya tienen Python/PyMongo?**
* **Respuesta:** Demuestra la arquitectura cloud empresarial: configuramos el pipeline `pl_cosmos_a_datalake_quicktrack` (Copy Data desde Azure Cosmos DB hacia Azure Blob Storage) y aplicamos filtrado selectivo en origen para eliminar los 5 metadatos internos de Cosmos DB (`_rid`, `_self`, `_etag`, `_attachments`, `_ts`), dejando una capa intermedia limpia en la nube desacoplada de la base transaccional.

**10. ¿Cómo funciona la actualización en tiempo real entre la API y Power BI?**
* **Respuesta:** Power BI (`powerbi/mongoBD_ev2.pbip`) ejecuta el script `powerbi/extraer_quicktrack.py` conectado directamente a MongoDB Atlas usando el parámetro `RutaProyecto`. Cuando ingresamos o actualizamos órdenes vía Swagger (`POST /ordenes`, `PUT /ordenes/{id}/estado`), Atlas persiste al instante y al presionar **Actualizar** en Power BI se re-ejecutan las agregaciones y se recalculan las 17 medidas DAX en vivo (como en nuestra demo donde Sur pasa a 50,0 % de cancelación). Además, tenemos `refresh_pipeline.py` y un cron en GitHub Actions para automatizar exportaciones periódicas.

**11. ¿Por qué la relación entre `ordenes` y `valoraciones` usa filtro cruzado en ambas direcciones en Power BI?**
* **Respuesta:** Porque son colecciones 1:1 y necesitamos que medidas como `Canceladas con valoración` (`CALCULATE(COUNTROWS(valoraciones), ordenes[estado] = "Cancelado")`) y los filtros por zona desde `rutas` propaguen correctamente el contexto de filtro hacia `valoraciones` y viceversa.

**12. ¿Cuál fue el hallazgo de negocio más importante del dashboard y qué recomendarían a la gerencia?**
* **Respuesta:** Tres hallazgos accionables: (1) **Zona Centro** es el punto crítico absoluto (47,1 % cancelación, puntaje 2,71/5 y rutas de 1.553 km promedio; destinos críticos Puerto Montt 38,9 % y Arica 37,5 %); (2) **Transferencia** tiene 31,2 % de cancelación (requiere validación previa de pago); y (3) el **82 % de desfase de estados** más los **6,0 días fijos** de entrega exigen centralizar actualizaciones en la API y agregar el atributo `fecha_comprometida_sla`.
