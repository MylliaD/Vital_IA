# check_modules.py
import importlib

# Lista de módulos que usamos en app_streamlit.py
modulos = [
    "streamlit",
    "pandas",
    "matplotlib",
    "torch",
    "sentence_transformers",
    "sklearn",
    "xgboost"
]

# Módulos locales
local_modulos = [
    "src.config.urgency_levels",
    "src.data.load_dataset",
    "src.features.clean_data",
    "src.features.filter_data",
    "src.models.model",
    "src.pipeline.pipeline",
    "src.utils.helpers",
    "src.visualizaciones.charts"
]

def check_modulos(modulos_lista, tipo="Externo"):
    print(f"\n--- Comprobando módulos {tipo} ---")
    for m in modulos_lista:
        try:
            importlib.import_module(m)
            print(f"[OK] {m}")
        except ModuleNotFoundError:
            print(f"[FALTA] {m}")

if __name__ == "__main__":
    check_modulos(modulos)
    check_modulos(local_modulos, tipo="Local")
