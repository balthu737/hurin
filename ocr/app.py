from flask import Flask, request, jsonify
from ocr import extraer_datos


app = Flask(__name__)
@app.route("/procesar", methods=["POST"])
def procesar():
    file = request.files.get("imagen")
    if not file:
        return jsonify({"error": "No se envió imagen"}), 400
    try:
        #datos = extraer_datos(file)
        datos = 2+2
        #return jsonify(datos), 200
        return datos
    except Exception as e:
        return jsonify({"error": "Error procesando imagen"}), 500
app.run(host="0.0.0.0", port=5001)

