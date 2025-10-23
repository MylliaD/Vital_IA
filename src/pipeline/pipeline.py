from src.data.load_dataset import cargar_dataset
from src.features.clean_data import limpiar_datos
from src.features.filter_data import filtrar_columnas
from src.utils.helpers import detectar_nulos, eliminar_duplicados

# 🔧 Esta es la que YA tenías (la dejamos igual)
def ejecutar_pipeline(ruta_dataset):
    df = cargar_dataset(ruta_dataset)
    print("✅ Dataset cargado correctamente")

    df = limpiar_datos(df)
    print("🧹 Datos limpiados")

    df = filtrar_columnas(df)
    print("🔎 Columnas relevantes seleccionadas")

    nulos = detectar_nulos(df)
    print("📊 Nulos detectados:")
    print(nulos)

    df = eliminar_duplicados(df)
    print("♻️ Duplicados eliminados")

    return df

# ✅ Esta es la NUEVA que necesita Streamlit
def pipeline_completo(nombre_archivo="dataset_comunidad_senasoft_limpio_PRO.csv"):
    """
    Versión del pipeline pensada para Streamlit.
    No imprime, solo devuelve el dataset procesado.
    """
    df = cargar_dataset(nombre_archivo)
    df = limpiar_datos(df)

    columnas_interes = [
        "region", "ciudad", "nivel_urgencia",
        "acceso_a_internet", "zona_rural", "atencion_previa_del_gobierno"
    ]
    df = filtrar_columnas(df, columnas_interes)

    df = eliminar_duplicados(df)
    return df
