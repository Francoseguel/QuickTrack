import os
import sys
import pandas as pd

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from config.database import get_database

def generar_dataset_powerbi():
    db = get_database()

    # Pipeline de agregación: normaliza cliente_id, cruza 3 colecciones y proyecta campos RICE
    pipeline = [
        {
            "$addFields": {
                "cliente_id_num": {
                    "$toInt": {
                        "$arrayElemAt": [{"$split": ["$cliente_id", "_"]}, 1]
                    }
                }
            }
        },
        {
            "$lookup": {
                "from": "rutas",
                "localField": "ruta_id",
                "foreignField": "_id",
                "as": "ruta_info"
            }
        },
        {"$unwind": {"path": "$ruta_info", "preserveNullAndEmptyArrays": True}},
        {
            "$lookup": {
                "from": "clientes",
                "localField": "cliente_id_num",
                "foreignField": "_id",
                "as": "cliente_info"
            }
        },
        {"$unwind": {"path": "$cliente_info", "preserveNullAndEmptyArrays": True}},
        {
            "$project": {
                "_id": 0,
                "orden_id": "$_id",
                "fecha_envio": 1,
                "estado": 1,
                "medio_pago": 1,
                "total": 1,
                "zona": {"$ifNull": ["$ruta_info.zona", "Sin Zona"]},
                "origen": {"$ifNull": ["$ruta_info.origen", "N/A"]},
                "destino": {"$ifNull": ["$ruta_info.destino", "N/A"]},
                "distancia_km": {"$ifNull": ["$ruta_info.distancia_km", 0]},
                "tipo_cliente": {"$ifNull": ["$cliente_info.tipo", "Regular"]}
            }
        }
    ]

    registros = list(db.ordenes_entrega.aggregate(pipeline))
    df = pd.DataFrame(registros)

    # Limpieza de fechas y columnas precalculadas para Power BI Web
    df["fecha_envio"] = pd.to_datetime(df["fecha_envio"]).dt.strftime("%Y-%m-%d")
    df["es_entregado"] = (df["estado"] == "Entregado").astype(int)
    df["es_cancelado"] = (df["estado"] == "Cancelado").astype(int)
    df["ingreso_entregado"] = df.apply(lambda r: r["total"] if r["estado"] == "Entregado" else 0, axis=1)
    df["ingreso_perdido"] = df.apply(lambda r: r["total"] if r["estado"] == "Cancelado" else 0, axis=1)

    os.makedirs(os.path.join(BASE_DIR, "data"), exist_ok=True)
    ruta_csv = os.path.join(BASE_DIR, "data", "quicktrack_analitica_limpio.csv")
    df.to_csv(ruta_csv, index=False, encoding="utf-8-sig")

    print(f"CSV generado con éxito: {ruta_csv}")
    print(f"Total registros exportados: {len(df)}")
    print(f"Cumplimiento (% Entregado): {df['es_entregado'].mean() * 100:.1f}%")

if __name__ == "__main__":
    generar_dataset_powerbi()