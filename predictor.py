"""Carga y uso del Pipeline exportado desde Jupyter."""
from pathlib import Path
import joblib
import pandas as pd

CAMPOS = ("battery_power", "ram", "int_memory", "px_height", "px_width", "mobile_wt")
CATEGORIAS = {0: "Gama baja", 1: "Gama media", 2: "Gama alta", 3: "Gama muy alta"}

def predecir(modelo, datos):
    valores = {}
    for campo in CAMPOS:
        try:
            valor = int(datos[campo])
        except (KeyError, ValueError, TypeError):
            raise ValueError("Introduce números enteros en todos los campos.") from None
        minimo = 0 if campo == "px_height" else 1
        if not minimo <= valor <= 1000000:
            raise ValueError("Revisa que las características tengan valores válidos.")
        valores[campo] = valor
    registro = pd.DataFrame([valores], columns=list(CAMPOS))
    categoria = int(modelo.predict(registro)[0])
    if categoria not in CATEGORIAS:
        raise ValueError("El modelo no corresponde a las cuatro categorías del proyecto.")
    return categoria, CATEGORIAS[categoria]

def cargar_modelo(ruta):
    # Cargar únicamente el archivo propio exportado desde Jupyter.
    return joblib.load(Path(ruta))
