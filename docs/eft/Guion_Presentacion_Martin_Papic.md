# Guion de Presentación Oral EFT (Máx. 6 min) — Martín Papic

* **Asignatura:** BDY0101 — Bases de Datos No Relacionales · **Docente:** Germán Barrientos Tereucán
* **Apoyo visual:** `Linea_Tiempo_Martin_Papic.pdf` + Diagrama de Arquitectura + Power BI (`mongoBD_ev2.pbip`)
* **Duración objetivo:** **5 min 20 s** (margen de 40 s bajo el límite de 6 minutos)
* **KPI asignado (IE15 — 10 %):** **Ingresos Totales (\$10.939.613) y Ticket Promedio (\$109.396)**

---

### 1. Contextualización y Justificación NoSQL — `0:00 – 1:05` *(Cubre IE2: 5 %)*
> "Buenas tardes profesor. Soy **Martín Papic** y presentaré la solución NoSQL y analítica de **QuickTrack**, una empresa de logística express que opera sobre 5 colecciones documentales (`ordenes_entrega`, `rutas`, `clientes`, `seguimiento` y `valoraciones`, 500 documentos en total).
>
> Elegimos **MongoDB Atlas** porque en cuatro cargas de trabajo empresariales reales NoSQL supera claramente a un motor relacional:
> 1. **Ingesta masiva de trazabilidad en tiempo real** —como QuickTrack o Uber—, donde `seguimiento.historial[]` crece con `$push` sin fragmentar tablas hijas;
> 2. **Catálogos heterogéneos y esquemas evolutivos** —como Mercado Libre o Amazon—, evitando cientos de columnas nulas;
> 3. **Sesiones y caché de alta concurrencia** —como Netflix o Spotify—, con lecturas sub-milisegundo clave-valor; y
> 4. **Análisis de relaciones complejas y detección de fraude** —como PayPal o LinkedIn—, donde grafos evitan `JOIN` recursivos costosos."

### 2. Flujo de Trabajo y Arquitectura — `1:05 – 2:10` *(Cubre IE3, IE4, IE5, IE6: 20 %)*
*(Apuntando a la Línea de Tiempo y al Diagrama de Arquitectura)*
> "Nuestro flujo de punta a punta parte en **MongoDB Atlas (M0, AWS São Paulo, Replica Set de 3 nodos, MongoDB 8.0)** configurado con RBAC, TLS (`certifi`), validación `$jsonSchema` y **3 índices estratégicos** (`estado + fecha_envio`, `ruta_id` y `orden_id` único). Con `explain()` verificamos que la consulta de órdenes de alto valor pasó de `COLLSCAN` (100 documentos) a `IXSCAN` (**27 documentos**) y redujo hasta un **78 %** los bytes transferidos.
>
> Sobre la base operan el **CRUD completo** (`crud_operations.py`) con actualizaciones atómicas (`$set` y `$push`) y borrado en cascada, y nuestra **API REST en FastAPI** (`api/main.py`) validada con Pydantic, middleware `X-Process-Time` y **12 de 12 pruebas automatizadas exitosas**, más el respaldo cloud en **Azure Data Factory** (`pl_cosmos_a_datalake_quicktrack`) que filtra metadatos internos (`_rid`, `_ts`)."

### 3. Participación Directa en Obtención y Transformación — `2:10 – 3:15` *(Cubre IE7, IE8, IE10: 15 %)*
> "Mi participación directa se centró en la **auditoría empírica RICE** (`scripts/rice_audit.py`), el **ETL analítico** (`scripts/etl_analitica.py`) y la **automatización de refresco** (`scripts/refresh_pipeline.py` y GitHub Actions).
>
> Evaluamos empíricamente 19 atributos con la fórmula `(R × I × C) ÷ E` y `R` normalizado entre 0 y 1: descartamos PII como `clientes.correo` y `clientes.nombre` (puntaje 0,12) y conservamos las variables núcleo (`rutas.zona`, `total`, `estado`, `fecha_envio`, `puntaje`). En extracción compleja aplicamos `$lookup` entre las 5 colecciones y `$unwind` sobre el arreglo anidado `seguimiento.historial[]` para generar una tabla plana de **302 eventos**, normalizando `cliente_id` (`"cli_99" → 99`), fechas ISO-8601 y montos `float64`."

### 4. Justificación de Power BI, Visualizaciones y Automatización — `3:15 – 4:05` *(Cubre IE9, IE13, IE14: 15 %)*
> "Elegimos **Power BI Desktop** por **cuatro capacidades técnicas**:
> 1. Conectividad nativa con Python/MongoDB Atlas, API REST y Azure Blob;
> 2. Motor Power Query (M) parametrizable (`RutaProyecto`);
> 3. Modelado analítico con **17 medidas DAX** versionables en `.pbip` (TMDL); y
> 4. Interactividad con filtros cruzados y actualización dinámica en vivo al presionar *Actualizar* (o vía cron en `refresh_analytics.yml`).
>
> Cada visual responde a un tipo de dato y área: tarjetas para lectura ejecutiva, barras agrupadas para comparar zonas discretas, matriz con formato condicional para mandos medios y embudo para las etapas de seguimiento."

### 5. Defensa del KPI Seleccionado — `4:05 – 5:20` *(Cubre IE15: 10 %)*
*(Mostrando Página 1 y Página 2 de Power BI)*
> "Para cerrar, defiendo el KPI **Ingresos Totales (\$10.939.613) y Ticket Promedio (\$109.396)**, calculados con `SUM(ordenes[total])` y `AVERAGE(ordenes[total])`, con **cuatro argumentos respaldados por evidencia real**:
> 1. **Concentración geográfica rentable:** **Poniente** concentra **\$2.751.194 (25,15 %)** de la facturación con solo 9,1 % de cancelación, señalando a Operaciones dónde proteger capacidad de flota;
> 2. **Estacionalidad para planificar recursos:** Al cruzarlo por período, detectamos picos como **2023-T2 (\$1.581.181 en 14 órdenes)**, clave para anticipar demanda;
> 3. **Estrategia comercial por medio de pago:** **Transferencia** domina Norte (50,4 %) y Poniente (41,2 %), mientras **Efectivo** domina Sur (53,7 %) y Centro (49,7 %), guiando convenios con pasarelas; y
> 4. **Protección frente a pérdidas por cancelación:** Las órdenes pagadas con **Transferencia** registran **31,2 % de cancelación** (frente a 17,6 % en Efectivo), lo que justifica validar el abono antes del despacho para resguardar la facturación real.
>
> Muchas gracias, quedo atento a sus preguntas."
