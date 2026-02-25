from .db import get_connection

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS imagenes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre_archivo VARCHAR(255) NOT NULL,
            ruta VARCHAR(255) NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS remitos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre_cliente VARCHAR(255) NOT NULL,
            numero_remito VARCHAR(100) NOT NULL,
            imagen_id INT,
            FOREIGN KEY (imagen_id) REFERENCES imagenes(id)
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

class Request():
    def cargar_datos(self, nombre, numero, filename, ruta):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO imagenes (nombre_archivo, ruta) VALUES (%s, %s)",
            (filename, ruta)
        )
        conn.commit()
        imagen_id = cursor.lastrowid
        cursor.execute(
            "INSERT INTO remitos (nombre_cliente, numero_remito, imagen_id) VALUES (%s, %s, %s)",
            (nombre, numero, imagen_id)
        )
        conn.commit()
        cursor.close()
        conn.close()
