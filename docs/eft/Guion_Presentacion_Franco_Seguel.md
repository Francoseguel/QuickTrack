# Guion de Presentación Oral EFT (Máx. 6 min) — Franco Seguel

* **Asignatura:** BDY0101 — Bases de Datos No Relacionales · **Docente:** Germán Barrientos Tereucán
* **Apoyo visual:** `Linea_Tiempo_Franco_Seguel.pdf` + Swagger UI (`localhost:8000/docs`) + Power BI (Página 4)
* **Duración objetivo:** **5 min 20 s** (margen de 40 s bajo el límite de 6 minutos)
* **KPI asignado (IE15 — 10 %):** **Tasa de Entrega (27,0 %) y Coherencia Operativa de Estados (18,0 %)**

---

### 1. Contextualización y Justificación NoSQL — `0:00 – 1:05` *(Cubre IE2: 5 %)*
> "Buenas tardes profesor. Soy **Franco Seguel** y presentaré la arquitectura NoSQL y el flujo analítico de **QuickTrack**, una empresa de logística express que gestiona envíos, rutas, seguimiento y valoraciones en formato documental.
>
> Una base NoSQL como **MongoDB Atlas** supera a una relacional en **cuatro cargas de trabajo empresariales reales**:
> 1. **Rastreo de eventos en tiempo real** (QuickTrack, FedEx, Uber), donde `$push` agrega estados al arreglo embebido `historial[]` en una sola escritura;
> 2. **Catálogos con esquemas heterogéneos** (Mercado Libre, Falabella), evitando tablas rígidas con nulos;
> 3. **Sesiones y caché de alta concurrencia** (Netflix, Spotify), con respuestas clave-valor en milisegundos; y
> 4. **Detección de fraude en redes complejas** (PayPal, LinkedIn), donde grafos evitan `JOIN` recursivos lentos."

### 2. Participación Directa: Atlas, CRUD, API FastAPI y Azure Data Factory — `1:05 – 2:55` *(Cubre IE3, IE4, IE5, IE6, IE7: 25 %)*
*(Apuntando a los hitos 2, 3 y 4 de la Línea de Tiempo)*
> "Mi participación directa abarcó la infraestructura NoSQL, la API y la extracción cloud:
> * **Despliegue MongoDB Atlas e ingesta (`cargar_atlas.py`):** Configuramos el clúster M0 (AWS São Paulo, Replica Set de 3 nodos), control de acceso RBAC, conexión TLS (`certifi`) y cargamos los 500 documentos normalizando la inconsistencia de llaves `"cli_99" → cliente_num_id: 99`. Creamos **3 índices estratégicos** y validamos con `explain()` el paso de `COLLSCAN` (100 docs) a `IXSCAN` (27 docs).
> * **CRUD transaccional y API REST (`crud_operations.py`, `api/main.py`):** Implementamos `POST /ordenes` (crea orden y seguimiento inicial), `GET /ordenes/{id}` (consulta compleja con `$lookup`), `PUT /ordenes/{id}/estado` (actualización atómica con `$set` y `$push` sobre `historial[]`) y `DELETE /ordenes/{id}` (borrado en cascada), todo validado con Pydantic, middleware `X-Process-Time` y **12/12 pruebas automatizadas**.
> * **Respaldo cloud y RICE:** Configuramos el pipeline `pl_cosmos_a_datalake_quicktrack` en **Azure Data Factory** (Cosmos DB → Blob Storage), filtrando los metadatos internos (`_rid`, `_self`, `_etag`, `_attachments`, `_ts`) bajo criterio RICE."

### 3. Conexión a Power BI, Visualizaciones y Automatización — `2:55 – 4:00` *(Cubre IE9, IE10, IE13, IE14: 20 %)*
> "Para explotar los datos elegimos **Power BI Desktop** por **cuatro razones técnicas**: (1) conectividad directa con MongoDB Atlas vía Python, API REST y Azure Blob; (2) transformación reproducible en Power Query (M); (3) **17 medidas DAX** versionadas en `.pbip` (TMDL); y (4) filtros cruzados con actualización en tiempo real.
>
> Al desanidar `seguimiento.historial[]` con `$unwind` generamos 302 eventos en `eventos_seguimiento`. Justificamos cada visual por su objetivo: el **embudo** muestra la caída entre etapas logísticas, las **columnas apiladas** exponen la desincronización de estados para TI, y el refresco en vivo (**Swagger → Atlas → botón Actualizar en Power BI**, complementado con `refresh_pipeline.py`) asegura reportes dinámicos al día."

### 4. Defensa del KPI Seleccionado — `4:00 – 5:20` *(Cubre IE15: 10 %)*
*(Mostrando Página 4: Cumplimiento y Calidad de Datos en Power BI)*
> "Defiendo el KPI compuesto **Tasa de Entrega (27,0 %) y Coherencia Operativa de Estados (18,0 %)**, calculados con `DIVIDE` y `CALCULATE` en DAX, respaldado en **cuatro argumentos concretos**:
> 1. **Visibilidad del embudo real de cumplimiento:** De 100 órdenes registradas, 69 llegan a *En tránsito* y solo **33 completan el hito Entregado**; a nivel zonal, **Poniente lidera con 40,9 %** mientras **Sur cae a 15,4 %**;
> 2. **Diagnóstico crítico de calidad de datos:** Solo el **18,0 %** de las órdenes coincide entre `ordenes_entrega.estado` y `seguimiento.estado_actual` (**82 órdenes desincronizadas** y 23 canceladas con valoración), lo que impide automatizar alertas sin sanear la fuente;
> 3. **Solución arquitectónica desde nuestra API:** El endpoint `PUT /ordenes/{id}/estado` en FastAPI actualiza ambas colecciones de forma coordinada (`$set` + `$push`), atacando la causa raíz del desfase; y
> 4. **Brecha de SLA detectada:** Las 33 entregas completadas registran exactamente **6,0 días**, impidiendo distinguir rutas rápidas de lentas; esto fundamenta recomendar la incorporación de un campo `fecha_comprometida_sla` para medir cumplimiento real a tiempo.
>
> Muchas gracias, quedo atento a sus preguntas."
