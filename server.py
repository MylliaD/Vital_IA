# server.py
from flask import Flask, request, jsonify
import os
import pandas as pd
from sentence_transformers import SentenceTransformer, util
from src.config.urgency_levels import URGENCY_LEVELS

# Inicializar app Flask
app = Flask(__name__)

# -------------------------------
# Cargar dataset
# -------------------------------
def cargar_dataset():
    base_path = os.path.dirname(os.path.realpath(__file__))
    file_name = "dataset_comunidades_senasoft_limpio_PRO2.csv"
    file_path = os.path.join(base_path, "dataset", file_name)
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"No se encontró el archivo en: {file_path}")
    df = pd.read_csv(file_path)
    return df

df = cargar_dataset()

# -------------------------------
# Cargar modelo embeddings
# -------------------------------
model = SentenceTransformer('all-MiniLM-L6-v2')
comentario_embeddings = model.encode(df['comentario'].astype(str).tolist(), convert_to_tensor=True)

# -------------------------------
# Función de búsqueda semántica
# -------------------------------
def buscar_comentarios_semantico(pregunta, categorias=None):
    df_filtrado = df.copy()
    if categorias:
        df_filtrado = df_filtrado[df_filtrado['categoria'].isin(categorias)]
    if df_filtrado.empty:
        return "No hay comentarios para mostrar."

    pregunta_embedding = model.encode(pregunta, convert_to_tensor=True)
    indices_filtrados = df_filtrado.index.tolist()
    embeddings_filtrados = comentario_embeddings[indices_filtrados]
    cos_scores = util.cos_sim(pregunta_embedding, embeddings_filtrados)[0]
    top_idx = cos_scores.argmax().item()

    comentario_relevante = df_filtrado.iloc[top_idx]['comentario']
    ciudad = df_filtrado.iloc[top_idx]['ciudad'] if 'ciudad' in df_filtrado.columns else "desconocida"
    categoria = df_filtrado.iloc[top_idx]['categoria'] if 'categoria' in df_filtrado.columns else "otros"
    nivel_urgencia = URGENCY_LEVELS.get(categoria, "No definido")

    respuesta = (
        f"La ciudad de {ciudad} tiene un problema relacionado con '{categoria}'.\n"
        f"Nivel de urgencia: {nivel_urgencia}\n"
        f"Comentario más relevante: {comentario_relevante}\n"
        "Sugerencia: revisar medidas de mitigación."
    )
    return respuesta

# -------------------------------
# Endpoint API
# -------------------------------
@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    pregunta = data.get("pregunta", "")
    categorias = data.get("categorias", None)
    respuesta = buscar_comentarios_semantico(pregunta, categorias)
    return jsonify({"respuesta": respuesta})

# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
