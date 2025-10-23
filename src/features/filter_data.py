import pandas as pd
import os
import re
import string

def limpiar_texto(texto):
    """Limpia el texto de comentarios"""
    if pd.isnull(texto):
        return ""
    texto = texto.lower()
    texto = re.sub(f"[{re.escape(string.punctuation)}]", "", texto)
    texto = re.sub(r"\d+", "", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto

def cargar_y_preparar_dataset(nombre_csv="dataset_comunidades_senasoft_limpio_PRO2.csv"):

    """
    Carga el CSV desde la carpeta dataset usando ruta absoluta,
    limpia comentarios y normaliza columnas.
    """
    # Obtener ruta absoluta desde la carpeta raíz Vital_IA
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ruta_csv = os.path.join(base_dir, "dataset", nombre_csv)

    if not os.path.exists(ruta_csv):
        raise FileNotFoundError(f"No se encontró el archivo: {ruta_csv}")

    df = pd.read_csv(ruta_csv)

    # Normalizar columnas
    if 'categoria_problema' in df.columns:
        df.rename(columns={'categoria_problema': 'categoria'}, inplace=True)
    if 'nivel_prioridad' in df.columns:
        df.rename(columns={'nivel_prioridad': 'nivel_urgencia'}, inplace=True)

    # Limpiar comentarios
    if 'comentario' in df.columns:
        df['comentario_limpio'] = df['comentario'].apply(limpiar_texto)
    else:
        df['comentario_limpio'] = ""

    # Asegurar columnas mínimas
    for col in ['categoria', 'nivel_urgencia']:
        if col not in df.columns:
            df[col] = "Desconocido"

    # Eliminar filas con datos críticos faltantes
    df = df.dropna(subset=['categoria', 'nivel_urgencia'])

    return df
