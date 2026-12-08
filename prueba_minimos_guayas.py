from Pandas.leer_excel import leer_excel
from Metodos.metodos import minimos_cuadrados

ruta_archivo = "DATASETS/dataset_original.xlsx"
df = leer_excel(ruta_archivo)


provincia = "GUAYAS"

datos_provincia = (df[df["provincia"] == provincia].sort_values(["anio", "semana"]))

columnas = ["anio", "semana", "semana_global", "casos_totales"]


# Muestra para minimos ultimas 8 filas del periodo entrenamiento
entrenamiento = datos_provincia[datos_provincia["anio"].between(2021,2024)]
prueba = datos_provincia[datos_provincia["anio"] == 2025]
muestra_minimos = entrenamiento[columnas].tail(8)


print("Muestra mínimos")
print(muestra_minimos.to_string(index = False))


x_minimos = muestra_minimos["semana_global"].tolist()
y_minimos = muestra_minimos["casos_totales"].tolist()


print("Ecuación mínimos cuadrados (Guayas):")
minimos_cuadrados(x_minimos, y_minimos, grado=1, decimales=4)
