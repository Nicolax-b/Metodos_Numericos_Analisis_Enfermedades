from leer_excel import leer_excel
from Metodos.metodos import minimos_cuadrados
ruta_archivo = "DATASETS/dataset_original.xlsx"
df = leer_excel(ruta_archivo)


provincia = "GUAYAS"

datos_provincia = (df[df["provincia"] == provincia].sort_values(["anio", "semana"]))

columnas = ["anio", "semana", "semana_global", "casos_totales"]


# Muestra para splines cubicos primeras 8 filas 2021
muestra_splines = datos_provincia[columnas].head(8)

# Muestra para minimos ultimas 8 filas del periodo entrenamiento
entrenamiento = datos_provincia[datos_provincia["anio"].between(2021,2023)]
muestra_minimos = entrenamiento[columnas].tail(8)


print("Muestra splines cúbicos")
print(muestra_splines.to_string(index = False))

print("Muestra mínimos")
print(muestra_minimos.to_string(index = False))


# Para pasar al metodo de splines
x_spline = muestra_splines["semana_global"].tolist()
y_spline = muestra_splines["casos_totales"].tolist()


x_minimos = muestra_minimos["semana_global"].tolist()
y_minimos = muestra_minimos["casos_totales"].tolist()



puntos_spline = list(zip(x_spline, y_spline))
print("Ecuación mínimos cuadrados (Guayas):")
minimos_cuadrados(x_minimos, y_minimos, grado=1, decimales=4)
