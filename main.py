from leer_excel import leer_excel

if __name__ == "__main__":
    ruta_archivo = "DATASETS/dataset_original.xlsx"
    df = leer_excel(ruta_archivo)
    print(df.head(20))
    