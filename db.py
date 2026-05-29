# ==========================================
# Archivo: db.py
# Descripción:
# Este archivo realiza la conexión
# entre Python y MySQL utilizando
# un pool de conexiones.

# Importamos mysql.connector
import mysql.connector

# Importamos el pool de conexiones
from mysql.connector import pooling

# ==========================================
# CONFIGURACIÓN DE LA BASE DE DATOS
# ==========================================

config_db = {
    "host": "localhost",      # Solo el host aquí
    "port": 3006,             # El puerto va en su propio parámetro como número entero
    "user": "root",
    "password": "12345678",   
    "database": "veterinaria_db"
}

# ==========================================
# CREACIÓN DEL POOL DE CONEXIONES
# ==========================================

try:
    
    pool = pooling.MySQLConnectionPool(
        pool_name="pool_veterinaria",
        pool_size=5,
        **config_db
    )

    print("✅ Conexión exitosa con MySQL")

except mysql.connector.Error as error:
    
    print("❌ Error al conectar con MySQL:", error)


# ==========================================
# FUNCIÓN PARA OBTENER CONEXIÓN
# ==========================================

def obtener_conexion():
    """
    Esta función devuelve una conexión
    disponible del pool.
    """

    return pool.get_connection()