# Guion de Presentación Oral EFT (Máx. 6 min) — Felipe Ángel

* **Asignatura:** BDY0101 — Bases de Datos No Relacionales · **Docente:** Germán Barrientos Tereucán
* **Apoyo visual:** `Linea_Tiempo_Felipe_Angel.pdf` + Power BI (`mongoBD_ev2.pbip`) + Demo Swagger (si alcanza tiempo o durante preguntas)
* **Duración objetivo:** **5 min 25 s** (margen de 35 s bajo el límite de 6 minutos)
* **KPI asignado (IE15 — 10 %):** **Tasa de Cancelación por Zona (23,0 % global · 47,1 % en Centro)**

---

### 1. Contextualización y Justificación NoSQL — `0:00 – 1:00` *(Cubre IE2: 5 %)*
> "Buenas tardes profesor. Soy **Felipe Ángel** y presentaré la solución de **QuickTrack**, donde transformamos registros logísticos NoSQL en un tablero interactivo de decisiones en tiempo real.
>
> Usar una base NoSQL como **MongoDB Atlas** resulta más eficiente que una relacional en **cuatro cargas de trabajo empresariales reales**:
> 1. **Trazabilidad de eventos en tiempo real** (QuickTrack, Uber), agregando hitos con `$push` en `historial[]` sin tablas intermedias;
> 2. **Catálogos con atributos variables** (Amazon, Mercado Libre), evitando columnas nulas y migraciones rígidas;
> 3. **Gestión de sesiones y caché masivo** (Netflix, Spotify), con accesos clave-valor de baja latencia; y
> 4. **Detección de fraude y grafos de relaciones** (PayPal, LinkedIn), evitando `JOIN` recursivos lentos."

### 2. Flujo de Trabajo y Arquitectura — `1:00 – 1:55` *(Cubre IE3, IE5, IE6: 15 %)*
*(Apuntando a la Línea de Tiempo)*
> "La arquitectura parte en **MongoDB Atlas** (`quicktrack_db`, 5 colecciones × 100 documentos, Replica Set de 3 nodos, RBAC y TLS), integrado con operaciones **CRUD completas** (`crud_operations.py`) y nuestra **API FastAPI** (`api/main.py`, 12/12 tests OK, Swagger UI) que permite crear órdenes, actualizar su estado en `ordenes_entrega` y `seguimiento` atómicamente y borrarlas en cascada, además del respaldo en **Azure Data Factory**."

### 3. Participación Directa en Obtención, Eficiencia y Transformación — `1:55 – 3:10` *(Cubre IE4, IE7, IE8, IE10: 20 %)*
> "Mi participación directa estuvo en tres pilares técnicos:
> * **Eficiencia y calidad de datos (`evaluar_eficiencia.py`, `validar_datos.py`):** Comprobamos con `explain()` que nuestros **3 índices** redujeron el escaneo de la consulta C1 de 100 documentos (`COLLSCAN`) a **27 documentos (`IXSCAN`)** y recortaron **−34 % y −78 %** de bytes con proyección y límite. Además, ejecutamos 14 controles de integridad descubriendo que el **82 %** de las órdenes tiene desincronizado el estado entre `ordenes_entrega` y `seguimiento`.
> * **Extracción directa Atlas → Power BI (`powerbi/extraer_quicktrack.py`):** Ejecuta agregaciones `$lookup` y `$unwind` sobre el arreglo anidado `seguimiento.historial[]` para generar **6 tablas planas** (`ordenes`, `clientes`, `rutas`, `seguimiento`, `eventos_seguimiento` con 302 filas y `valoraciones`) y calcula campos derivados como `dias_entrega`, `estado_coherente`, `critica` y `con_retraso`.
> * **Construcción del Dashboard (`mongoBD_ev2.pbip`):** 4 páginas, modelo de 6 tablas con filtro cruzado bidireccional y **17 medidas DAX** versionadas en TMDL."

### 4. Justificación de Power BI, Visualizaciones y Tiempo Real — `3:10 – 4:10` *(Cubre IE9, IE13, IE14: 15 %)*
> "Escogimos **Power BI Desktop** por **cuatro características técnicas**: (1) conectividad nativa con Python/Atlas, API REST y Azure Blob; (2) Power Query parametrizado (`RutaProyecto`); (3) motor analítico DAX versionable en `.pbip`; y (4) filtros cruzados con actualización en tiempo real.
>
> Justificamos el 100 % de las visualizaciones según dato y área: barras ordenadas para comparar cancelación por zona y destino, matriz con formato condicional para mandos medios, gráfico de dispersión para correlacionar distancia vs. cancelación, embudo para las etapas de seguimiento y columnas apiladas para auditar calidad de datos.
>
> En **tiempo real** (`DEMO_SWAGGER_POWERBI.md`), al insertar y cancelar órdenes desde Swagger sobre Atlas y presionar **Actualizar** en Power BI, las 17 medidas se recalculan al instante."

### 5. Defensa del KPI Seleccionado — `4:10 – 5:25` *(Cubre IE15: 10 %)*
*(Mostrando Página 2: Zonas y Rutas en Power BI)*
> "El KPI que defiendo es la **Tasa de Cancelación por Zona** (`DIVIDE(CALCULATE(COUNTROWS(ordenes), ordenes[estado]="Cancelado"), COUNTROWS(ordenes))`), cuyo valor global es **23,0 %**, con **cuatro argumentos concretos**:
> 1. **Brecha operativa de 6 veces entre zonas:** **Centro alcanza 47,1 %** de cancelación —más del doble del promedio y seis veces más que **Oriente (7,7 %)**—, indicando exactamente dónde intervenir primero;
> 2. **Correlación con extensión de rutas y destinos críticos:** El gráfico de dispersión muestra que Centro tiene las rutas más largas (**1.553 km promedio**), y los destinos críticos son **Puerto Montt (38,9 %)** y **Arica (37,5 %)** frente a La Serena (0 %);
> 3. **Impacto directo en la experiencia del cliente:** Centro también registra la peor satisfacción (**2,71/5**) y **47,1 % de valoraciones críticas (≤ 2)**, demostrando que cancelar envíos destruye retención; y
> 4. **Capacidad de alerta en tiempo real:** En nuestra demo en vivo, al ingresar 7 cancelaciones en **Sur** vía FastAPI y refrescar Power BI, Sur salta de 23,1 % a **50,0 %** y desplaza a Centro como zona crítica, permitiendo reacción gerencial inmediata.
>
> Muchas gracias, quedo atento a sus preguntas."
