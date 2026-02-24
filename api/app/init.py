from flask import Flask, send_from_directory
from flask_cors import CORS
from .routes import api
from .models import create_tables

def create_app():
    app = Flask(__name__)
    CORS(app)

    with app.app_context():
        create_tables()

    app.register_blueprint(api, url_prefix="/api")

    app.config["UPLOAD_FOLDER"] = "uploads"

    @app.route("/uploads/<filename>")
    def uploaded_file(filename):
        return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

    return app