# src/config/urgency_levels.py

# Definición de los niveles de urgencia en texto
URGENCY_LEVELS = {
    "otros": "Bajo",
    "infraestructura": "Medio",
    "conectividad": "Medio",
    "seguridad": "Alto",
    "medio_ambiente": "Medio",
    "educacion": "Medio",
    "salud": "Extremo"
}

# Orden interno para comparaciones
ORDEN_URGENCIA = {"Bajo": 1, "Medio": 2, "Alto": 3, "Extremo": 4}

def obtener_prioridad(categoria: str) -> str:
    """
    Devuelve el nivel de urgencia textual según la categoría.
    Si la categoría no está definida, retorna "Bajo".
    """
    if not isinstance(categoria, str):
        return "Bajo"
    return URGENCY_LEVELS.get(categoria.lower(), "Bajo")

def comparar_urgencias(cat1: str, cat2: str) -> str:
    """
    Compara dos categorías y devuelve cuál tiene mayor urgencia.
    """
    p1 = ORDEN_URGENCIA[obtener_prioridad(cat1)]
    p2 = ORDEN_URGENCIA[obtener_prioridad(cat2)]

    if p1 > p2:
        return f"{cat1.capitalize()} tiene mayor urgencia que {cat2}."
    elif p1 < p2:
        return f"{cat2.capitalize()} tiene mayor urgencia que {cat1}."
    else:
        return f"Ambas categorías ({cat1} y {cat2}) tienen el mismo nivel de urgencia."
