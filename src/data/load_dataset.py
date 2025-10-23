# src/data/load_dataset.py
import os
import pandas as pd

def cargar_dataset(ruta_dataset):
    """
    Carga un archivo CSV sin duplicar rutas.
    Soporta rutas como 'dataset/archivo.csv' o 'archivo.csv'.
    """

    # Validar si la ruta apunta directamente al archivo correcto
    if os.path.exists(ruta_dataset):
        ruta_final = ruta_dataset
    else:
        # Intentar buscar dentro de la carpeta dataset/
        posible_ruta = os.path.join("dataset", ruta_dataset)
        if os.path.exists(posible_ruta):
            ruta_final = posible_ruta
        else:
            raise FileNotFoundError(f"No se encontró el archivo: {ruta_dataset}")

    print(f"[INFO] Cargando dataset desde: {ruta_final}")
    df = pd.read_csv(ruta_final)
    print(f"[INFO] Dataset cargado con {df.shape[0]} filas y {df.shape[1]} columnas.")
    return df
