import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="PR-11", layout="wide")
st.title("Planes y servicios de un gimnasio")
st.caption("SALOME NAVARRO PINEDA")
# Implementa carga, filtros, indicadores y visualizaciones de tu solución.

@st.cache_data
def cargar_datos():
    # 1. Lectura de CSV con coma y codificación UTF-8, concatenando A y B en orden
    ops_a = pd.read_csv("operaciones_a.csv", sep=",", encoding="utf-8")
    ops_b = pd.read_csv("operaciones_b.csv", sep=",", encoding="utf-8")
    catalogo = pd.read_csv("catalogo.csv", sep=",", encoding="utf-8")

    df = pd.concat([ops_a, ops_b], ignore_index=True)

    # 2. Eliminar duplicados por id_evento conservando la primera aparición
    df = df.drop_duplicates(subset=["id_evento"], keep="first").copy()

    # 3. Limpiar espacios en sede y estado; completar sedes vacías con 'Sin registro'
    df["sede"] = df["sede"].fillna("").astype(str).str.strip().replace("", "Sin registro")
    df["estado_norm"] = df["estado"].fillna("").astype(str).str.strip().str.lower()

    # 4. Convertir fecha con formato %d/%m/%Y y columnas numéricas de forma segura
    df["fecha_dt"] = pd.to_datetime(df["fecha"], format="%d/%m/%Y", errors="coerce")
    for col in ["cantidad", "valor_unitario", "tiempo_min"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Cruzar con catálogo mediante left merge many_to_one
    df = pd.merge(
        df,
        catalogo,
        on="id_item",
        how="left",
        validate="many_to_one",
        indicator="_merge",
    )

    # 5. Imputar únicamente valor_unitario faltante con valor_referencia (sin tocar negativos)
    mask_imp = df["valor_unitario"].isna() & df["valor_referencia"].notna()
    df.loc[mask_imp, "valor_unitario"] = df.loc[mask_imp, "valor_referencia"]

    # 6. Rechazar filas inválidas según reglas de calidad
    rechazo = (
        df["fecha_dt"].isna()
        | (df["_merge"] != "both")
        | df["cantidad"].isna()
        | (df["cantidad"] <= 0)
        | df["valor_unitario"].isna()
        | (df["valor_unitario"] < 0)
        | df["tiempo_min"].isna()
        | (df["tiempo_min"] < 0)
    )
    validas = df.loc[~rechazo].drop(columns=["_merge"]).copy()

    # 7. Variables derivadas sin redondeo intermedio y nivel con prioridad np.select
    validas["importe"] = validas["cantidad"] * validas["valor_unitario"]
    validas["costo_total"] = validas["cantidad"] * validas["costo_referencia"]
    validas["margen"] = validas["importe"] - validas["costo_total"]
    validas["mes"] = validas["fecha_dt"].dt.strftime("%Y-%m")
    validas["nivel"] = np.select(
        [validas["tiempo_min"] > 30, validas["cantidad"] >= 4],
        ["Crítica", "Alta"],
        default="Normal",
    )

    # Filtrar estado activo del caso ('pagado')
    return validas[validas["estado_norm"] == "pagado"].copy()


df_pagado = cargar_datos()

# Filtros en barra lateral: sede, categoría y rango de fechas
st.sidebar.header("Filtros")
sedes = st.sidebar.multiselect(
    "Sede",
    sorted(df_pagado["sede"].unique()),
    default=sorted(df_pagado["sede"].unique()),
)
categorias = st.sidebar.multiselect(
    "Categoría",
    sorted(df_pagado["categoria"].unique()),
    default=sorted(df_pagado["categoria"].unique()),
)

f_min = df_pagado["fecha_dt"].min().date()
f_max = df_pagado["fecha_dt"].max().date()
rango = st.sidebar.date_input(
    "Rango de fechas",
    value=(f_min, f_max),
    min_value=f_min,
    max_value=f_max,
)

# Manejar selección de una sola fecha o rango completo de dos fechas
if isinstance(rango, tuple) and len(rango) == 2:
    ini, fin = rango
elif isinstance(rango, tuple) and len(rango) == 1:
    ini, fin = rango[0], f_max
else:
    ini, fin = rango, f_max

mascara = (
    df_pagado["sede"].isin(sedes)
    & df_pagado["categoria"].isin(categorias)
    & df_pagado["fecha_dt"].dt.date.between(ini, fin)
)
filtrado = df_pagado.loc[mascara].copy()

# Validar si el filtro dejó resultados vacíos
if filtrado.empty:
    st.warning("Sin coincidencias con los filtros seleccionados.")
    st.stop()

# Indicadores principales calculados sobre el conjunto filtrado
col1, col2, col3, col4 = st.columns(4)
col1.metric("Operaciones Pagadas", len(filtrado))
col2.metric("Importe Total (COP)", f"${filtrado['importe'].sum():,.2f}")
col3.metric("Margen Total (COP)", f"${filtrado['margen'].sum():,.2f}")
col4.metric("Tiempo Promedio (min)", f"{filtrado['tiempo_min'].mean():.2f}")

# Gráficos con títulos y unidades explícitas
g1, g2 = st.columns(2)
with g1:
    st.subheader("Importe total por categoría (COP)")
    st.bar_chart(filtrado.groupby("categoria")["importe"].sum())

with g2:
    st.subheader("Tiempo promedio de atención por sede (min)")
    st.bar_chart(filtrado.groupby("sede")["tiempo_min"].mean())

st.subheader("Importe mensual (COP)")
st.line_chart(filtrado.groupby("mes")["importe"].sum())

# Tabla filtrada y descarga en CSV sincronizada con los filtros
st.subheader("Registros filtrados")
cols = [
    "id_evento",
    "fecha",
    "sede",
    "nombre_item",
    "categoria",
    "cantidad",
    "importe",
    "margen",
    "tiempo_min",
    "nivel",
]
st.dataframe(filtrado[cols], hide_index=True, use_container_width=True)

csv_filtrado = filtrado[cols].to_csv(index=False).encode("utf-8")
st.download_button(
    "Descargar resultado en CSV",
    data=csv_filtrado,
    file_name="operaciones_pagadas_filtradas.csv",
    mime="text/csv",
)