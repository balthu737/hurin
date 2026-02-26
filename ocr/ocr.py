import pytesseract
import cv2
import numpy as np
from PIL import Image
import re


def extraer_datos(file):
    file_bytes = np.frombuffer(file.read(), np.uint8)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
    pil_image = Image.fromarray(thresh)
    texto = pytesseract.image_to_string(pil_image, lang="spa")
    nombre = None
    numero = None
    match_numero = re.search(r"\b\d{4,}\b", texto)
    if match_numero:
        numero = match_numero.group()
    match_nombre = re.search(r"Nombre[:\s]+(.+)", texto, re.IGNORECASE)
    if match_nombre:
        nombre = match_nombre.group(1).strip()
    return {
        "nombre": nombre,
        "numero": numero
    }