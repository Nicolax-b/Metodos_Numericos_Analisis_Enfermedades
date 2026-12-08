from Pandas.leer_excel import leer_excel
from Metodos.metodos import spline_cubico_natural

def evaluar_tramo(spline, i, semana):
    dx = semana - spline["x"][i]
    a = spline["a"][i]
    b = spline["b"][i]
    c = spline["c"][i]
    d = spline["d"][i]

    return a + b * dx + c * dx**2 + d * dx**3

def imprimir_polinomios(spline):
    print("\n [!] Spline cúbico natural de Guayas")
    for i in range(spline["n_tramos"]):
        inicio = spline["x"][i]
        fin = spline["x"][i+1]
        a = spline["a"][i]
        b = spline["b"][i]
        c = spline["c"][i]
        d = spline["d"][i]
        
        print(f"Semanas abarcadas: {inicio} a {fin}")
        print(f"S(x) = {a:.4f} {b:+.4f}(x - {inicio}) " f"{c:+.4f}(x - {inicio})² {d:+.4f}(x - {inicio})³")
        dx = f"(x - {inicio:g})"
        expresion = ( f"{a:.8f} {b:+.8f}*{dx} " f"{c:+.8f}*{dx}^2 {d:+.8f}*{dx}^3")
        print(f"Función({expresion}, {inicio:g}, {fin:g})")

def imprimir_comprobar_tramo(spline):
    print("\n [!] Comprobación de los tramos")
    for i in range(spline["n_tramos"]):
        inicio = spline["x"][i]
        fin = spline["x"][i + 1]

        print(f"Tramo [{inicio}, {fin}] en semana {inicio}: "
              f"{evaluar_tramo(spline, i, inicio):.4f}")
        print(f"Tramo [{inicio}, {fin}] en semana {fin}: "
              f"{evaluar_tramo(spline, i, fin):.4f}")

def prueba_incompleto(spline, semana_oculta, casos_reales):
    for i in range(spline["n_tramos"]):
        inicio = spline["x"][i]
        fin = spline["x"][i + 1]

        if inicio < semana_oculta < fin:
            casos_estimados = evaluar_tramo(spline, i, semana_oculta)
            error_absoluto = abs(casos_reales - casos_estimados)

            if casos_reales != 0:
                error_relativo_porcentual = (error_absoluto/abs(casos_reales))*100
            else: 
                error_relativo_porcentual = None

            print(f"\nSemana oculta: {semana_oculta}")
            print(f"Tramo utilizado: [{inicio:g}, {fin:g}]")
            print(f"Casos observados: {casos_reales:.0f}")
            print(f"Casos estimados: {casos_estimados:.4f}")
            print(f"Error absoluto: {error_absoluto:.4f} casos")
            print(f"Error relativo porcentual: {error_relativo_porcentual:.4f} %")
            return

    raise ValueError("Elige una semana interior para poder interpolar.")



if __name__ == "__main__":

    ### Lectura de Datos
    ruta_archivo = "DATASETS/dataset_original.xlsx"
    df = leer_excel(ruta_archivo)

    ### Filtrado
    provincia = "GUAYAS"

    datos_provincia = (df[df["provincia"] == provincia].sort_values(["anio", "semana"]))

    columnas = ["anio", "semana", "semana_global", "casos_totales"]
    
    # Muestra para splines cubicos primeras 8 filas 2021
    muestra_splines = datos_provincia[columnas].head(8)

    ## Splines Semanas Completas 
    print("Muestra splines cúbicos")
    print(muestra_splines.to_string(index = False))

    # Datos metodo de splines completos
    x_spline = muestra_splines["semana_global"].tolist()
    y_spline = muestra_splines["casos_totales"].tolist()



    ### Splines Semanas completas
    spline = spline_cubico_natural(x_spline, y_spline) # Coeficientes
    imprimir_polinomios(spline)
    imprimir_comprobar_tramo(spline)


    
    ### Spline Semanas incompletas
    semana_oculta = 4
    es_semana_oculta = muestra_splines["semana_global"] == semana_oculta
    casos_reales = muestra_splines.loc[es_semana_oculta, "casos_totales"].iloc[0]

    muestra_visible = muestra_splines.loc[~es_semana_oculta]


    x_visible = muestra_visible["semana_global"].tolist()
    y_visible = muestra_visible["casos_totales"].tolist()
    
    ### Spline Semanas Incompletas
    spline_prueba = spline_cubico_natural(x_visible, y_visible)
    prueba_incompleto(spline_prueba, semana_oculta, casos_reales)