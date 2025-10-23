# src/models/model.py
import joblib
import os
import pandas as pd
from sklearn.preprocessing import LabelEncoder

BASE_PATH = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
MODEL_PATH = os.path.join(BASE_PATH, "models_saved", "xgb_model.pkl")

def cargar_modelo():
    """Carga el modelo entrenado XGBoost"""
    return joblib.load(MODEL_PATH)

def predecir_urgencia(model, categoria, comentario):
    """Predice nivel de urgencia basado en categoría y comentario"""
    le = LabelEncoder()
    categoria_num = le.fit_transform([categoria])[0]
    comentario_len = len(comentario)
    X = pd.DataFrame([[categoria_num, comentario_len]], columns=['categoria_num','comentario_len'])
    pred = model.predict(X)[0]
    return pred
