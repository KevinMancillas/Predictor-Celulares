"""Servidor local Flask para el proyecto de Ciencia de Datos."""
from pathlib import Path
from flask import Flask, render_template, request
from predictor import CAMPOS, cargar_modelo, predecir

BASE = Path(__file__).resolve().parent
ARCHIVO_MODELO = BASE / "modelo_celulares.pkl"
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024
modelo = None

@app.route("/", methods=["GET", "POST"])
def inicio():
    global modelo
    resultado = None
    categoria = None
    error = None
    datos = {campo: "" for campo in CAMPOS}
    if request.method == "POST":
        datos = {campo: request.form.get(campo, "") for campo in CAMPOS}
        if not ARCHIVO_MODELO.is_file():
            error = "Falta modelo_celulares.pkl. Copia tu archivo exportado de Jupyter a la carpeta del proyecto."
        else:
            try:
                if modelo is None:
                    modelo = cargar_modelo(ARCHIVO_MODELO)
                categoria, resultado = predecir(modelo, datos)
            except ValueError as exc:
                error = str(exc)
            except Exception as exc:
                app.logger.exception("No se pudo cargar o usar el modelo")
                error = "No se pudo utilizar el modelo. Comprueba que exportaste el Pipeline completo y utilizas las mismas versiones de Python y scikit-learn. Consulta la terminal para más detalles."
    return render_template("index.html", datos=datos, resultado=resultado,
                           categoria=categoria, error=error,
                           modelo_disponible=ARCHIVO_MODELO.is_file())

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
