from flask import Flask, request, jsonify
from ocr_utils import extraer_datos

def api():
    app = Flask(__name__)
    @app.route("/procesar", methods=["POST"])
    def procesar():
        file = request.files.get("imagen")
        if not file:
            return jsonify({"error": "No se envió imagen"}), 400
        try:
            datos = extraer_datos(file)
            return jsonify(datos), 200
        except Exception as e:
            return jsonify({"error": "Error procesando imagen"}), 500

