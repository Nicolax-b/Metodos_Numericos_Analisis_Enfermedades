import pandas as pd

def leer_excel(ruta_archivo, hoja="semanal_provincia"):
    df = pd.read_excel(ruta_archivo, sheet_name=hoja, engine="openpyxl")
    df["fecha_inicio"] = pd.to_datetime(df["fecha_inicio"])
    df["fecha_fin"] = pd.to_datetime(df["fecha_fin"])
    df = df.sort_values(["provincia", "semana_global"]).reset_index(drop=True)
    return df

def obtener_provincias(df, provincia, anio_max=None, columna_y="casos_totales"):
    datos = df[df["provincia"].str.upper() == provincia.upper()].copy()
    if anio_max is not None:
        datos = datos[datos["anio"] <= anio_max]
    datos = datos.sort_values("semana_global")

    x = datos["semana_global"].to_numpy(dtype=float)
    y = datos[columna_y].to_numpy(dtype=float)
    return x, y, datos