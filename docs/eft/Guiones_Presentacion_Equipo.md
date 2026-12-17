# Guiones de Presentación Oral EFT — Equipo QuickTrack (BDY0101)

* **Asignatura:** BDY0101 — Bases de Datos No Relacionales · **Docente:** Germán Barrientos Tereucán
* **Fecha:** 17/12/2026 · **Duración máxima:** 6 minutos por estudiante (guiones calibrados a ~5:20 min)
* **Regla de los 4 (100 % en rúbrica):** Cada integrante cubre exactamente **4** cargas de trabajo NoSQL (IE2), **4** razones técnicas de Power BI (IE9) y **4** argumentos con cifras reales para su KPI (IE15).

---

## 1. Guion — Martín Papic
* **Apoyo visual:** `Linea_Tiempo_Martin_Papic.pdf` + Power BI (Pág. 1 y 2)
* **KPI IE15 (10 %):** Ingresos Totales (\$10.939.613) y Ticket Promedio (\$109.396)

### `0:00 – 1:05` · Contextualización y 4 cargas NoSQL (IE2)
> "Buenas tardes profesor. Soy **Martín Papic** y presentaré la solución NoSQL y analítica de **QuickTrack**, una empresa de logística express que opera sobre 5 colecciones documentales (`ordenes_entrega`, `rutas`, `clientes`, `seguimiento` y `valoraciones`, 500 documentos en total).
>
> Elegimos **MongoDB Atlas** porque en **cuatro cargas de trabajo empresariales reales** NoSQL supera a una base relacional:
> 1. **Ingesta masiva de trazabilidad en tiempo real** —como QuickTrack o Uber—, donde `seguimiento.historial[]` crece con `$push` sin tablas hijas;
> 2. **Catálogos heterogéneos y esquemas evolutivos** —como Mercado Libre o Amazon—, evitando cientos de columnas nulas;
> 3. **Sesiones y caché de alta concurrencia** —como Netflix o Spotify—, con lecturas clave-valor en milisegundos; y
> 4. **Análisis de relaciones complejas y detección de fraude** —como PayPal o LinkedIn—, donde grafos evitan `JOIN` recursivos lentos."

### `1:05 – 2:10` · Flujo y Arquitectura (IE3–IE6) *(Mostrando la Línea de Tiempo)*
> "Nuestro flujo parte en **MongoDB Atlas (M0, AWS São Paulo, Replica Set de 3 nodos, MongoDB 8.0)** configurado con RBAC, TLS (`certifi`), validación `$jsonSchema` y **3 índices estratégicos** (`estado + fecha_envio`, `ruta_id` y `orden_id` único). Con `explain()` comprobamos que la consulta de órdenes de alto valor pasó de `COLLSCAN` (100 docs) a `IXSCAN` (**27 docs**) y redujo hasta **78 %** los bytes transferidos.
>
> Sobre la base operan el **CRUD completo** (`crud_operations.py`) con actualizaciones atómicas (`$set` y `$push`) y borrado en cascada, nuestra **API REST en FastAPI** (`api/main.py`) validada con Pydantic y **12 de 12 pruebas exitosas**, y el respaldo cloud en **Azure Data Factory** (`pl_cosmos_a_datalake_quicktrack`) que filtra metadatos internos (`_rid`, `_ts`)."

### `2:10 – 3:15` · Mi participación directa (IE7, IE8, IE10)
> "Mi participación directa se centró en la **auditoría empírica RICE** (`rice_audit.py`), el **ETL analítico** (`etl_analitica.py`) y la **automatización de refresco** (`refresh_pipeline.py` y GitHub Actions).
>
> Evaluamos 19 atributos con `(R × I × C) ÷ E` y `R` entre 0 y 1: descartamos datos PII como `clientes.correo` y `clientes.nombre` (0,12) y conservamos las variables núcleo (`rutas.zona`, `total`, `estado`, `fecha_envio`, `puntaje`). En extracción compleja aplicamos `$lookup` entre las 5 colecciones y `$unwind` sobre el arreglo anidado `seguimiento.historial[]` para generar **302 eventos planos**, normalizando `cliente_id` (`cli_99 → 99`), fechas ISO-8601 y montos `float64`."

### `3:15 – 4:05` · Power BI, visualizaciones y tiempo real (IE9, IE13, IE14)
> "Elegimos **Power BI Desktop** por **cuatro características técnicas**: (1) conectividad nativa con Python/MongoDB Atlas, API REST y Azure Blob; (2) Power Query (M) parametrizable (`RutaProyecto`); (3) **17 medidas DAX** versionables en `.pbip` (TMDL); y (4) filtros cruzados con actualización en vivo al presionar *Actualizar* (y cron automatizado en `refresh_analytics.yml`).
>
> Cada gráfico responde a un área: tarjetas para Gerencia General, barras agrupadas para comparar zonas discretas, matriz con formato condicional para Operaciones y embudo para Supervisión Logística."

### `4:05 – 5:20` · Defensa del KPI en vivo (IE15) *(Cambiar a Power BI Pág. 1–2 y hacer clic en la barra Poniente)*
> "Cierro defendiendo el KPI **Ingresos Totales (\$10.939.613) y Ticket Promedio (\$109.396)** (`SUM` y `AVERAGE` de `ordenes[total]`) con **cuatro argumentos respaldados por evidencia real**:
> 1. **Concentración geográfica rentable:** **Poniente** concentra **\$2.751.194 (25,15 %)** de la facturación con solo 9,1 % de cancelación, indicando dónde proteger la flota;
> 2. **Estacionalidad operativa:** Detectamos picos como **2023-T2 (\$1.581.181 en 14 órdenes)**, clave para planificar capacidad;
> 3. **Mix de medios de pago por zona:** **Transferencia** domina Norte (50,4 %) y Poniente (41,2 %), mientras **Efectivo** domina Sur (53,7 %) y Centro (49,7 %), guiando convenios con pasarelas; y
> 4. **Protección de ingresos frente a cancelación:** **Transferencia** tiene **31,2 % de cancelación** (vs. 17,6 % en Efectivo), lo que justifica validar el abono antes del despacho.
>
> Muchas gracias, quedo atento a sus preguntas."

---

## 2. Guion — Felipe Ángel
* **Apoyo visual:** `Linea_Tiempo_Felipe_Angel.pdf` + Power BI (Pág. 2: Zonas y Rutas)
* **KPI IE15 (10 %):** Tasa de Cancelación por Zona (23,0 % global · 47,1 % Centro)

### `0:00 – 1:00` · Contextualización y 4 cargas NoSQL (IE2)
> "Buenas tardes profesor. Soy **Felipe Ángel** y presentaré la solución de **QuickTrack**, donde transformamos registros logísticos NoSQL en un tablero interactivo de decisiones en tiempo real.
>
> Una base NoSQL como **MongoDB Atlas** supera a una relacional en **cuatro cargas de trabajo empresariales reales**:
> 1. **Trazabilidad de eventos en tiempo real** (QuickTrack, Uber), agregando hitos con `$push` en `historial[]` sin tablas intermedias;
> 2. **Catálogos con atributos variables** (Amazon, Mercado Libre), evitando columnas nulas;
> 3. **Sesiones y caché de alta concurrencia** (Netflix, Spotify), con accesos clave-valor en milisegundos; y
> 4. **Detección de fraude y grafos de relaciones** (PayPal, LinkedIn), evitando `JOIN` recursivos lentos."

### `1:00 – 1:55` · Flujo y Arquitectura (IE3, IE5, IE6) *(Mostrando la Línea de Tiempo)*
> "La arquitectura parte en **MongoDB Atlas** (`quicktrack_db`, 5 colecciones × 100 documentos, Replica Set de 3 nodos, RBAC y TLS), integrado con operaciones **CRUD completas** (`crud_operations.py`) y nuestra **API FastAPI** (`api/main.py`, 12/12 tests OK, Swagger UI) que crea órdenes, actualiza su estado en `ordenes_entrega` y `seguimiento` atómicamente y las borra en cascada, más el respaldo en **Azure Data Factory**."

### `1:55 – 3:10` · Mi participación directa (IE4, IE7, IE8, IE10)
> "Mi participación directa estuvo en tres pilares técnicos:
> * **Eficiencia y calidad (`evaluar_eficiencia.py`, `validar_datos.py`):** Con `explain()` comprobamos que nuestros **3 índices** redujeron el escaneo de C1 de 100 docs (`COLLSCAN`) a **27 docs (`IXSCAN`)** y recortaron hasta **78 %** de bytes. Además, con 14 controles de integridad detectamos que el **82 %** de las órdenes tiene desincronizado el estado entre `ordenes_entrega` y `seguimiento`.
> * **Extracción directa Atlas → Power BI (`extraer_quicktrack.py`):** Ejecuta `$lookup` y `$unwind` sobre el arreglo anidado `seguimiento.historial[]` generando **6 tablas planas** (incluyendo 302 filas en `eventos_seguimiento`) y campos derivados (`dias_entrega`, `estado_coherente`, `critica`, `con_retraso`).
> * **Dashboard Power BI (`mongoBD_ev2.pbip`):** 4 páginas, 6 tablas con filtro cruzado bidireccional y **17 medidas DAX** versionadas en TMDL."

### `3:10 – 4:10` · Power BI, visualizaciones y tiempo real (IE9, IE13, IE14)
> "Escogimos **Power BI Desktop** por **cuatro razones técnicas**: (1) conectividad directa con Python/Atlas, API REST y Azure Blob; (2) Power Query parametrizado (`RutaProyecto`); (3) lenguaje DAX versionable en `.pbip`; y (4) filtros cruzados con actualización en tiempo real.
>
> Justificamos el 100 % de las visuales por dato y área: barras ordenadas para comparar zonas y destinos, matriz con formato condicional para mandos medios, dispersión para correlacionar distancia vs. cancelación, embudo para etapas de seguimiento y columnas apiladas para calidad de datos.
>
> En tiempo real (`DEMO_SWAGGER_POWERBI.md`), al crear y cancelar órdenes desde Swagger y presionar **Actualizar** en Power BI, las 17 medidas se recalculan al instante."

### `4:10 – 5:25` · Defensa del KPI en vivo (IE15) *(Cambiar a Power BI Pág. 2 y hacer clic en la barra Centro)*
> "Defiendo la **Tasa de Cancelación por Zona** (`DIVIDE(CALCULATE(COUNTROWS(ordenes), ordenes[estado]="Cancelado"), COUNTROWS(ordenes))`), cuyo valor global es **23,0 %**, con **cuatro argumentos concretos**:
> 1. **Brecha operativa de 6 veces:** **Centro llega a 47,1 %** —el doble del promedio y 6 veces más que **Oriente (7,7 %)**—, definiendo la prioridad inmediata;
> 2. **Correlación con distancia y destinos críticos:** El gráfico de dispersión muestra que Centro tiene las rutas más largas (**1.553 km prom.**), y los destinos críticos son **Puerto Montt (38,9 %)** y **Arica (37,5 %)** frente a La Serena (0 %);
> 3. **Impacto en satisfacción:** Centro marca el peor puntaje (**2,71/5**) y **47,1 % de valoraciones críticas (≤ 2)**; y
> 4. **Alerta en tiempo real:** En la demo en vivo, 7 cancelaciones en **Sur** vía Swagger llevan la zona de 23,1 % a **50,0 %**, desplazando a Centro al refrescar Power BI.
>
> Muchas gracias, quedo atento a sus preguntas."

---

## 3. Guion — Franco Seguel
* **Apoyo visual:** `Linea_Tiempo_Franco_Seguel.pdf` + Power BI (Pág. 4: Cumplimiento y Calidad)
* **KPI IE15 (10 %):** Tasa de Entrega (27,0 %) y Coherencia Operativa de Estados (18,0 %)

### `0:00 – 1:05` · Contextualización y 4 cargas NoSQL (IE2)
> "Buenas tardes profesor. Soy **Franco Seguel** y presentaré la arquitectura NoSQL y el flujo analítico de **QuickTrack**, empresa de logística express que gestiona envíos, rutas, seguimiento y valoraciones en formato documental.
>
> Una base NoSQL como **MongoDB Atlas** supera a una relacional en **cuatro cargas de trabajo empresariales reales**:
> 1. **Rastreo de eventos en tiempo real** (QuickTrack, FedEx, Uber), donde `$push` agrega estados al arreglo embebido `historial[]` en una sola escritura;
> 2. **Catálogos con esquemas heterogéneos** (Mercado Libre, Falabella), evitando tablas rígidas con nulos;
> 3. **Sesiones y caché de alta concurrencia** (Netflix, Spotify), con respuestas clave-valor en milisegundos; y
> 4. **Detección de fraude en redes complejas** (PayPal, LinkedIn), donde grafos evitan `JOIN` recursivos lentos."

### `1:05 – 2:55` · Mi participación directa: Atlas, CRUD, API y ADF (IE3–IE7) *(Mostrando la Línea de Tiempo)*
> "Mi participación directa abarcó la infraestructura NoSQL, la API y la extracción cloud:
> * **MongoDB Atlas e ingesta (`cargar_atlas.py`):** Configuramos el clúster M0 (AWS São Paulo, Replica Set de 3 nodos), RBAC, TLS (`certifi`) y cargamos los 500 documentos normalizando la inconsistencia `"cli_99" → cliente_num_id: 99`. Creamos **3 índices estratégicos** y comprobamos con `explain()` el paso de `COLLSCAN` (100 docs) a `IXSCAN` (27 docs).
> * **CRUD transaccional y API REST (`crud_operations.py`, `api/main.py`):** Implementamos `POST /ordenes`, `GET /ordenes/{id}` (con `$lookup`), `PUT /ordenes/{id}/estado` (actualización atómica con `$set` y `$push` sobre `historial[]`) y `DELETE /ordenes/{id}` (borrado en cascada), validados con Pydantic, middleware `X-Process-Time` y **12/12 pruebas automatizadas**.
> * **Respaldo cloud y RICE:** Configuramos el pipeline `pl_cosmos_a_datalake_quicktrack` en **Azure Data Factory** (Cosmos DB → Blob Storage), filtrando metadatos internos (`_rid`, `_self`, `_etag`, `_attachments`, `_ts`) bajo criterio RICE."

### `2:55 – 4:00` · Power BI, visualizaciones y tiempo real (IE9, IE10, IE13, IE14)
> "Elegimos **Power BI Desktop** por **cuatro razones técnicas**: (1) conectividad directa con MongoDB Atlas vía Python, API REST y Azure Blob; (2) Power Query (M) reproducible; (3) **17 medidas DAX** versionables en `.pbip` (TMDL); y (4) filtros cruzados con actualización en tiempo real.
>
> Al desanidar `seguimiento.historial[]` con `$unwind` generamos 302 eventos en `eventos_seguimiento`. Justificamos cada visual por su área: el **embudo** muestra la caída entre etapas para Supervisión, las **columnas apiladas** exponen la desincronización de estados para TI, y el refresco en vivo (**Swagger → Atlas → Actualizar en Power BI**, más `refresh_pipeline.py`) mantiene los reportes siempre actualizados."

### `4:00 – 5:20` · Defensa del KPI en vivo (IE15) *(Cambiar a Power BI Pág. 4 y mostrar el Embudo y las Columnas Apiladas)*
> "Defiendo el KPI **Tasa de Entrega (27,0 %) y Coherencia Operativa de Estados (18,0 %)**, calculados con `DIVIDE` y `CALCULATE` en DAX, respaldado en **cuatro argumentos concretos**:
> 1. **Visibilidad del embudo real:** De 100 órdenes, 69 llegan a *En tránsito* y solo **33 completan Entregado**; por zona, **Poniente lidera con 40,9 %** mientras **Sur cae a 15,4 %**;
> 2. **Diagnóstico de calidad de datos:** Solo **18,0 %** de las órdenes coincide entre `ordenes_entrega.estado` y `seguimiento.estado_actual` (**82 desincronizadas** y 23 canceladas con valoración), impidiendo automatizar alertas sin sanear la fuente;
> 3. **Solución desde nuestra API:** El endpoint `PUT /ordenes/{id}/estado` actualiza ambas colecciones juntas (`$set` + `$push`), eliminando la causa raíz del desfase; y
> 4. **Brecha de SLA:** Las 33 entregas marcan exactamente **6,0 días**, impidiendo distinguir rutas rápidas de lentas; esto fundamenta sumar un campo `fecha_comprometida_sla` para medir cumplimiento real a tiempo.
>
> Muchas gracias, quedo atento a sus preguntas."
