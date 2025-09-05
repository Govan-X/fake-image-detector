from flask import Flask, request, jsonify
from werkzeug.exceptions import RequestEntityTooLarge
from PIL import Image
import io
import os

# ======= Config =======
MAX_MB = 10
ALLOWED_MIME = {"image/png"}
ALLOWED_EXT = {"png"}
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "*")  # p.ej. "https://sigma161.com"
PORT = int(os.getenv("PORT", "8000"))

# ======= App =======
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_MB * 1024 * 1024   # 10 MB

# CORS simple (sin depender de flask-cors)
@app.after_request
def add_cors_headers(resp):
    resp.headers["Access-Control-Allow-Origin"] = ALLOWED_ORIGINS
    resp.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    return resp

@app.route("/analyze", methods=["OPTIONS"])
def preflight():
    return ("", 204)

# ======= Modelo (inyectable) =======
# Aquí es donde conectamos tu modelo real.
from model_impl import load_model, predict_label

model = load_model()  # Carga única al arrancar

def bad_request(msg, code=400):
    return jsonify({"error": msg}), code

@app.errorhandler(RequestEntityTooLarge)
def too_large(_e):
    return bad_request(f"Archivo supera {MAX_MB} MB.", 413)

def valid_file_name(filename: str) -> bool:
    if not filename or "." not in filename:
        return False
    ext = filename.rsplit(".", 1)[-1].lower()
    return ext in ALLOWED_EXT

@app.route("/analyze", methods=["POST"])
def analyze():
    if "foto" not in request.files:
        return bad_request("Falta el campo 'foto'.")

    f = request.files["foto"]
    if f.filename == "":
        return bad_request("Nombre de archivo vacío.")
    if not valid_file_name(f.filename):
        return bad_request("El archivo debe tener extensión .png.")

    # Validar MIME (cuando el navegador lo manda)
    mime = f.mimetype or ""
    if mime not in ALLOWED_MIME:
        return bad_request("El archivo debe ser de tipo image/png.")

    # Leer imagen
    try:
        img = Image.open(io.BytesIO(f.read())).convert("RGB")
    except Exception:
        return bad_request("Imagen inválida o corrupta.")

    # Predicción usando tu modelo
    try:
        label = predict_label(model, img)  # "FALSA" o "VERDADERA"
    except Exception as e:
        # Log en servidor y mensaje genérico al cliente
        print("Predict error:", e)
        return bad_request("Error al procesar la imagen.", 500)

    return jsonify({"label": label})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
