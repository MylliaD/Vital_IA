# src/pipeline/training_pipeline.py

from src.pipeline.pipeline import ejecutar_pipeline
from src.models.model import ModeloDummy

def entrenar_modelo(ruta_dataset="dataset/dataset_comunidades_senasoft_limpio_PRO2.csv"):
    """
    Ejecuta el pipeline completo y entrena un modelo dummy.
    """
    # Ejecutar pipeline de preprocesamiento
    df = ejecutar_pipeline(ruta_dataset)

    # Crear columna objetivo "target" si no existe
    if 'target' not in df.columns:
        df['target'] = 0  # Dummy target para ejemplo

    # Separar features (X) y target (y)
    X = df.drop(columns=['target'])
    y = df['target']

    # Entrenar modelo dummy (ejemplo)
    modelo = ModeloDummy()
    modelo.fit(X, y)

    preds = modelo.predict(X)
    print("[INFO] Predicciones ejemplo:", preds[:5])

    return modelo
