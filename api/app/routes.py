from flask import Blueprint, request, jsonify, current_app
from .db import get_connection
import os
from werkzeug.utils import secure_filename

api = Blueprint("api", __name__)

@api.route("/remitos", methods=["POST"])
def crear_remito():
    data = request.json

    nombre = data.get("nombre_cliente")
    numero = data.get("numero_remito")
    imagen_id = data.get("imagen_id")

    if not nombre or not numero:
        return jsonify({"error": "Faltan datos"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO remitos (nombre_cliente, numero_remito, imagen_id) VALUES (%s, %s, %s)",
        (nombre, numero, imagen_id)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Remito creado correctamente"}), 201

@api.route("/", methods=["GET"])
def home():
    return jsonify({"message": "API Remitos funcionando"})

@api.route("/remitos/<int:id>/imagen", methods=["POST"])
def subir_imagen(id):
    if "imagen" not in request.files:
        return {"error": "No se envió imagen"}, 400

    file = request.files["imagen"]

    if file.filename == "":
        return {"error": "Nombre inválido"}, 400

    filename = secure_filename(file.filename)

    upload_folder = os.path.join(current_app.root_path, "uploads")
    os.makedirs(upload_folder, exist_ok=True)

    filepath = os.path.join(upload_folder, filename)
    file.save(filepath)

    # Guardar ruta en DB
    from .db import get_connection
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE remitos SET imagen=%s WHERE id=%s",
        (filename, id)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Imagen subida correctamente"}