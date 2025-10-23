# src/utils/helpers.py
import pandas as pd

def detectar_nulos(df: pd.DataFrame):
    """Devuelve conteo de nulos por columna."""
    return df.isnull().sum()

def eliminar_duplicados(df: pd.DataFrame):
    """Elimina filas duplicadas."""
    return df.drop_duplicates()
