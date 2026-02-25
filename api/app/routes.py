from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
import os
from app.models import Request

api = Blueprint("api", __name__)
sql = Request()

@api.route("/cargar_datos", methods=["POST"])
def crear_remito():
    nombre = request.form.get("nombre_cliente")
    numero = request.form.get("numero_remito")
    file = request.files.get("imagen")
    UPLOAD_FOLDER = "uploads"
    if not nombre or not numero or not file:
        return jsonify({"error": "Faltan datos"}), 400
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    filename = secure_filename(file.filename)
    ruta = os.path.join(UPLOAD_FOLDER, filename)
    file.save(ruta)
    sql.cargar_datos(nombre, numero, filename, ruta)
    return jsonify({"message": "Remito creado correctamente"}), 201

@api.route("/", methods=["GET"])
def home():
    return jsonify({"message": "API Remitos funcionando"})



