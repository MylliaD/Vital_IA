import pandas as pd

def limpiar_datos(df):
    """
    Limpieza básica del dataset:
    - Eliminar duplicados
    - Reemplazar espacios vacíos por NaN
    - Manejar valores nulos
    """
    # Eliminar duplicados
    df = df.drop_duplicates()

    # Reemplazar espacios vacíos por NaN
    df.replace(["", " ", "  "], pd.NA, inplace=True)

    # Llenar nulos: numéricos con media y texto con 'SIN_DATO'
    for col in df.columns:
        if df[col].dtype == "object":
            df[col].fillna("SIN_DATO", inplace=True)
        else:
            df[col].fillna(df[col].mean(), inplace=True)

    print("✅ Limpieza básica realizada desde clean_data.py")
    return df
