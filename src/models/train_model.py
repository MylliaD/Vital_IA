import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score
import xgboost as xgb
import joblib
import os

# -------------------------------
# Cargar dataset
# -------------------------------
BASE_PATH = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
FILE_PATH = os.path.join(BASE_PATH, "dataset", "dataset_comunidades_senasoft_limpio_PRO2.csv")
df = pd.read_csv(FILE_PATH)

# -------------------------------
# Preprocesamiento
# -------------------------------
URGENCY_MAP = {"Bajo": 1, "Medio": 2, "Alto": 3, "Extremo": 4}
df['nivel_de_urgencia_num'] = df['nivel_de_urgencia'].map(URGENCY_MAP)

le = LabelEncoder()
df['categoria_num'] = le.fit_transform(df['categoria'])

# Feature simple: longitud del comentario
df['comentario_len'] = df['comentario'].astype(str).apply(len)

# Features y target
X = df[['categoria_num', 'comentario_len']]
y = df['nivel_de_urgencia_num']

# Separar train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# -------------------------------
# Entrenamiento XGBoost
# -------------------------------
model = xgb.XGBRegressor(
    n_estimators=200,
    learning_rate=0.1,
    max_depth=4,
    random_state=42
)

model.fit(X_train, y_train)

# Predicción y R²
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
print(f"✅ R² en test: {r2*100:.2f}%")

# -------------------------------
# Guardar modelo automáticamente
# -------------------------------
SAVE_PATH = os.path.join(BASE_PATH, "models_saved")
os.makedirs(SAVE_PATH, exist_ok=True)
joblib.dump(model, os.path.join(SAVE_PATH, "xgb_model.pkl"))
print(f"💾 Modelo guardado en {os.path.join(SAVE_PATH, 'xgb_model.pkl')}")
