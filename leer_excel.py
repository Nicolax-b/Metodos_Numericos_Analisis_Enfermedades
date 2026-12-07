import numpy as np
import pandas as pd


def leer_excel(ruta_archivo,hoja_dssa="DSSA_2021_2024",hoja_dcsa="DCSA_DG_2021_2025"):
    dssa = pd.read_excel(ruta_archivo, sheet_name=hoja_dssa, engine="openpyxl")
    dcsa = pd.read_excel(ruta_archivo, sheet_name=hoja_dcsa, engine="openpyxl")

    dssa.columns = dssa.columns.str.strip()
    dcsa.columns = dcsa.columns.str.strip()

    columna_anio_dssa = [c for c in dssa.columns if c.lower().startswith("a") and "o" in c.lower()][0]
    columna_anio_dcsa = [c for c in dcsa.columns if c.lower().startswith("a") and "o" in c.lower()][0]

    provincias = ["GUAYAS", "MANABI", "MANABÍ"]

    dssa_gm = dssa[dssa["Provincia"].astype(str).str.upper().isin(provincias)].copy()
    dssa_gm["anio"] = pd.to_numeric(dssa_gm[columna_anio_dssa], errors="coerce")
    dssa_gm["semana"] = pd.to_numeric(dssa_gm["Semana"], errors="coerce")
    dssa_gm["Total"] = pd.to_numeric(dssa_gm["Total"], errors="coerce").fillna(0)
    dssa_gm["provincia"] = dssa_gm["Provincia"].astype(str).str.upper().replace({"MANABÍ": "MANABI"})
    dssa_sem = (dssa_gm.groupby(["anio", "semana", "provincia"], as_index=False)["Total"].sum().rename(columns={"Total": "casos_dssa"}))

    dcsa_gm = dcsa[dcsa["Prov Domic"].astype(str).str.upper().isin(provincias)].copy()
    dcsa_gm["anio"] = pd.to_numeric(dcsa_gm[columna_anio_dcsa], errors="coerce")
    dcsa_gm["semana"] = pd.to_numeric(dcsa_gm["SE"], errors="coerce")
    dcsa_gm["provincia"] = dcsa_gm["Prov Domic"].astype(str).str.upper().replace({"MANABÍ": "MANABI"})
    dcsa_sem = (dcsa_gm.groupby(["anio", "semana", "provincia"], as_index=False).size().rename(columns={"size": "casos_dcsa"})    )

    df = pd.merge(dssa_sem, dcsa_sem, on=["anio", "semana", "provincia"], how="outer")
    df["casos_dssa"] = df["casos_dssa"].fillna(0)
    df["casos_dcsa"] = df["casos_dcsa"].fillna(0)
    df["casos_totales"] = df["casos_dssa"] + df["casos_dcsa"]

    calendario = (
        df[["anio", "semana"]].drop_duplicates()
        .sort_values(["anio", "semana"])
        .reset_index(drop=True)
    )
    calendario["semana_global"] = np.arange(1, len(calendario) + 1)

    df = df.merge(calendario, on=["anio", "semana"], how="left")
    df = df.sort_values(["provincia", "semana_global"]).reset_index(drop=True)

    df["anio"] = df["anio"].astype(int)
    df["semana"] = df["semana"].astype(int)
    df["semana_global"] = df["semana_global"].astype(int)

    return df