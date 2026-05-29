# ==========================================
# CRUD DE CONSULTAS
# ==========================================

# Importamos conexión
from db import obtener_conexion

# Importamos logger
from logger import registrar_log

# Importamos validaciones
from validators import *


# ==========================================
# REGISTRAR CONSULTA
# ==========================================

def registrar_consulta():

    print("\n🩺 REGISTRO DE CONSULTA")

    motivo = input("Motivo de consulta: ")
    fecha = input("Fecha (YYYY-MM-DD): ")
    tratamiento = input("Tratamiento: ")
    id_mascota = input("ID de la mascota: ")


    # ==========================================
    # VALIDACIONES
    # ==========================================

    if not validar_texto(motivo):

        print("\n❌ El motivo no puede estar vacío")
        return


    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = """
        INSERT INTO consultas
        (motivo, fecha, tratamiento, id_mascota)
        VALUES (%s, %s, %s, %s)
        """

        valores = (
            motivo,
            fecha,
            tratamiento,
            id_mascota
        )

        cursor.execute(sql, valores)

        conexion.commit()

        print("\n✅ Consulta registrada correctamente")

        registrar_log(f"Se registró consulta: {motivo}")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# MOSTRAR CONSULTAS
# ==========================================

def mostrar_consultas():

    print("\n📋 LISTA DE CONSULTAS")

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = """
        SELECT consultas.id_consulta,
               consultas.motivo,
               consultas.fecha,
               consultas.tratamiento,
               mascotas.nombre
        FROM consultas
        INNER JOIN mascotas
        ON consultas.id_mascota = mascotas.id_mascota
        """

        cursor.execute(sql)

        resultados = cursor.fetchall()


        for consulta in resultados:

            print(f'''
ID Consulta: {consulta[0]}
Motivo: {consulta[1]}
Fecha: {consulta[2]}
Tratamiento: {consulta[3]}
Mascota: {consulta[4]}
-----------------------------
''')


        registrar_log("Se mostraron las consultas")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()