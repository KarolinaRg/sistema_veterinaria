# ==========================================
# Archivo: logger.py
# Descripción:
# Este archivo se encarga de guardar
# el historial de acciones del sistema.
# ==========================================

# Importamos logging
import logging


# ==========================================
# CONFIGURACIÓN DEL LOG
# ==========================================

logging.basicConfig(
    filename="historial/historial.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


# ==========================================
# FUNCIÓN PARA GUARDAR EVENTOS
# ==========================================

def registrar_log(mensaje):
    """
    Guarda mensajes dentro del archivo log.
    """

    logging.info(mensaje)

# ==========================================
# MOSTRAR HISTORIAL
# ==========================================

def mostrar_historial():

    try:

        with open(
            "historial/historial.log",
            "r",
            encoding="latin-1"
        ) as archivo:

            contenido = archivo.read()

            print("\n📄 HISTORIAL DEL SISTEMA\n")

            print(contenido)


    except Exception as error:

        print("\n❌ Error al leer historial:", error)