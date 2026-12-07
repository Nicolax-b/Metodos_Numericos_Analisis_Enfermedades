from leer_excel import leer_excel

ruta_archivo = "DATASETS/dataset_original.xlsx"
df = leer_excel(ruta_archivo)


provincia = ["MANABI" , "MANABÍ"]

datos_provincia = (df[df["provincia"].isin(provincia)].sort_values(["anio", "semana"]))

columnas = ["anio", "semana", "semana_global", "casos_totales"]


# Muestra para splines cubicos primerar 8 filas
muestra_splines = datos_provincia[columnas].head(8)

# Muestra para minimos ultimas 8 filas del periodo entrenamiento
entrenamiento = datos_provincia[datos_provincia["anio"].between(2021,2024)]
muestra_minimos = entrenamiento[columnas].tail(8)


print("Muestra splines cúbicos")
print(muestra_splines.to_string(index = False))

print("Muestra mínimos")
print(muestra_minimos.to_string(index = False))


# Para pasar al metodo de splines
x_spline = muestra_splines["semana_global"].tolist()
y_spline = muestra_splines["casos_totales"].tolist()

puntos_spline = list(zip(x_spline, y_spline))

