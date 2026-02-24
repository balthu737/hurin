from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
import os
from .models import Request

api = Blueprint("api", __name__)
sql = Request()

@api.route("/cargar_datos", methods=["POST"])
def crear_remito():

    nombre = request.form.get("nombre_cliente")
    numero = request.form.get("numero_remito")
    file = request.files.get("imagen")

    if not nombre or not numero or not file:
        return jsonify({"error": "Faltan datos"}), 400

    filename = secure_filename(file.filename)
    file.save(os.path.join("uploads", filename))

    sql.cargarremito(nombre, numero, filename)

    return jsonify({"message": "Remito creado correctamente"}), 201

@api.route("/", methods=["GET"])
def home():
    return jsonify({"message": "API Remitos funcionando"})



