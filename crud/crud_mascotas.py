# ==========================================
# CRUD DE MASCOTAS
# ==========================================

# Importamos conexión
from db import obtener_conexion

# Importamos logger
from logger import registrar_log

# Importamos validaciones
from validators import *


# ==========================================
# REGISTRAR MASCOTA
# ==========================================

def registrar_mascota():

    print("\n🐱 REGISTRO DE MASCOTA")

    nombre = input("Nombre: ")
    especie = input("Especie: ")
    raza = input("Raza: ")
    edad = input("Edad: ")
    id_dueño = input("ID del dueño: ")


    # ==========================================
    # VALIDACIONES
    # ==========================================

    if not validar_texto(nombre):

        print("\n❌ El nombre no puede estar vacío")
        return


    if not edad.isdigit():

        print("\n❌ La edad debe ser numérica")
        return


    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = """
        INSERT INTO mascotas
        (nombre, especie, raza, edad, id_dueño)
        VALUES (%s, %s, %s, %s, %s)
        """

        valores = (
            nombre,
            especie,
            raza,
            edad,
            id_dueño
        )

        cursor.execute(sql, valores)

        conexion.commit()

        print("\n✅ Mascota registrada correctamente")

        registrar_log(f"Se registró mascota: {nombre}")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# MOSTRAR MASCOTAS
# ==========================================

def mostrar_mascotas():

    print("\n📋 LISTA DE MASCOTAS")

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = """
        SELECT mascotas.id_mascota,
               mascotas.nombre,
               mascotas.especie,
               mascotas.raza,
               mascotas.edad,
               dueños.nombre
        FROM mascotas
        INNER JOIN dueños
        ON mascotas.id_dueño = dueños.id_dueño
        """

        cursor.execute(sql)

        resultados = cursor.fetchall()


        for mascota in resultados:

            print(f"""
ID Mascota: {mascota[0]}
Nombre: {mascota[1]}
Especie: {mascota[2]}
Raza: {mascota[3]}
Edad: {mascota[4]}
Dueño: {mascota[5]}
-----------------------------
""")


        registrar_log("Se mostraron las mascotas")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()