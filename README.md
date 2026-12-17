# QuickTrack — Solución Integral NoSQL, ETL Analítico y BI (EFT BDY0101)

**Evaluación Final Transversal (EFT)** · **BDY0101 — Bases de Datos No Relacionales** · Duoc UC
**Caso de Negocio:** QuickTrack (Forma B — Logística Express Nacional)
**Docente:** Germán Barrientos Tereucán · **Fecha:** 17/12/2026
**Integrantes:** Martín Papic · Felipe Ángel · Franco Seguel

Este repositorio (rama `martin`) consolida la versión final de la solución tecnológica de **QuickTrack**, integrando la base documental en **MongoDB Atlas** (`quicktrack_db`), ingesta y normalización ETL, consultas complejas e índices optimizados, operaciones CRUD, **API REST en FastAPI**, auditoría empírica **RICE**, automatización de refresco y el **Dashboard interactivo en Power BI** (4 páginas, 17 medidas DAX) conectado en tiempo real.

---

## Entregables EFT (`docs/eft/`)

| Entregable | Archivo | Descripción |
| :--- | :--- | :--- |
| **Informe Técnico EFT (PDF)** | `docs/eft/Informe_Tecnico_EFT_QuickTrack.pdf` | Documento tamaño carta con portada, tabla de contenido, apartados 1–7, IE1–IE14, diagramas, evidencias y espacios listos para capturas de Power BI. |
| **Líneas de Tiempo (PDF)** | `docs/eft/Linea_Tiempo_Martin_Papic.pdf`<br>`docs/eft/Linea_Tiempo_Felipe_Angel.pdf`<br>`docs/eft/Linea_Tiempo_Franco_Seguel.pdf` | Recurso visual individual desde la contextualización del problema hasta la visualización en Power BI. |
| **Guiones Orales (< 6 min)** | `docs/eft/Guion_Presentacion_Martin_Papic.md`<br>`docs/eft/Guion_Presentacion_Felipe_Angel.md`<br>`docs/eft/Guion_Presentacion_Franco_Seguel.md` | Guiones cronometrados cubriendo IE2–IE16 (incluye 4 argumentos por KPI para IE15). |
| **Banco de Preguntas (IE17)** | `docs/eft/Banco_Preguntas_Tecnicas_IE17.md` | Preguntas técnicas frecuentes del docente con respuestas fundamentadas en el código y datos reales. |

---

## Arquitectura y Estructura del Repositorio

```text
QuickTrack/
├── api/                        # API RESTful FastAPI (CRUD + endpoints analíticos + middleware)
├── config/database.py          # Conexión MongoDB Atlas (TLS certifi + dotenv)
├── data/                       # 5 colecciones JSON originales (100 docs c/u) + data/export/
├── docs/
│   ├── eft/                    # Entrega Final Transversal (Informe PDF, líneas de tiempo, guiones)
│   ├── diagramas/              # Diagramas de arquitectura y modelo estrella (PNG/SVG/MMD)
│   ├── evidencias/             # Capturas reales (ETL, índices, CRUD, Swagger)
│   └── DEMO_SWAGGER_POWERBI.md # Guion de demostración en vivo Swagger → Atlas → Power BI
├── powerbi/
│   ├── mongoBD_ev2.pbip        # Dashboard real en Power BI (4 páginas, 17 medidas DAX)
│   ├── extraer_quicktrack.py   # Extracción directa MongoDB Atlas → 6 DataFrames
│   ├── medidas_quicktrack.tmdl # Medidas DAX versionadas
│   └── csv/                    # Respaldo offline de las 6 tablas limpias
├── scripts/
│   ├── cargar_atlas.py         # Ingesta inicial y normalización cliente_id → cliente_num_id
│   ├── consultas_nosql.py      # 3 índices estratégicos + consultas C1–C3
│   ├── consultas_complementarias.py # Consultas C4–C5 (satisfacción y cancelación por zona)
│   ├── evaluar_eficiencia.py   # Pruebas explain() (IXSCAN vs COLLSCAN), bytes y latencia
│   ├── crud_operations.py      # Ciclo CRUD completo con $push y borrado en cascada
│   ├── validar_datos.py        # 14 controles de integridad (detecta 82% desfase de estados)
│   ├── probar_api.py           # 12 pruebas automatizadas de la API FastAPI
│   ├── rice_audit.py           # Auditoría empírica RICE sobre las 5 colecciones
│   ├── etl_analitica.py        # Pipeline ETL completo a modelo estrella (data/export/)
│   ├── refresh_pipeline.py     # Orquestador de actualización automatizada
│   └── validar_etl.py          # Verificación post-ETL
└── .github/workflows/refresh_analytics.yml # Automatización programada de refresco
```

---

## Reproducción Rápida

```bash
git checkout martin
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env   # Completar MONGO_URI

# 1. Probar conexión y pipeline
python -m config.database
python scripts/consultas_nosql.py
python scripts/evaluar_eficiencia.py
python scripts/etl_analitica.py

# 2. Levantar API REST (Swagger en http://127.0.0.1:8000/docs)
python -m uvicorn api.main:app --reload --port 8000

# 3. Abrir Power BI Desktop -> powerbi/mongoBD_ev2.pbip y presionar Actualizar
```
