# ==========================================
# MANEJO DE ARCHIVOS JSON
# ==========================================

# Importamos librerías
import json

# Importamos conexión
from db import obtener_conexion

# Importamos logger
from logger import registrar_log


# ==========================================
# EXPORTAR DUEÑOS A JSON
# ==========================================

def exportar_dueños_json():

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)

        sql = "SELECT * FROM dueños"

        cursor.execute(sql)

        datos = cursor.fetchall()


        with open(
            "json/dueños.json",
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )


        print("\n✅ Dueños exportados correctamente")

        registrar_log("Se exportaron dueños a JSON")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# EXPORTAR MASCOTAS A JSON
# ==========================================

def exportar_mascotas_json():

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)

        sql = "SELECT * FROM mascotas"

        cursor.execute(sql)

        datos = cursor.fetchall()


        with open(
            "json/mascotas.json",
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )


        print("\n✅ Mascotas exportadas correctamente")

        registrar_log("Se exportaron mascotas a JSON")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# EXPORTAR CONSULTAS A JSON
# ==========================================

def exportar_consultas_json():

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)

        sql = "SELECT * FROM consultas"

        cursor.execute(sql)

        datos = cursor.fetchall()


        with open(
            "json/consultas.json",
            "w",
            encoding="utf-8"
        ) as archivo:

            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False,
                default=str
            )


        print("\n✅ Consultas exportadas correctamente")

        registrar_log("Se exportaron consultas a JSON")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# RESTAURAR DUEÑOS DESDE JSON
# ==========================================

def restaurar_dueños_json():

    try:

        with open(
            "json/dueños.json",
            "r",
            encoding="utf-8"
        ) as archivo:

            datos = json.load(archivo)


        conexion = obtener_conexion()
        cursor = conexion.cursor()


        # ==========================================
        # LIMPIAR TABLA
        # ==========================================

        cursor.execute("TRUNCATE TABLE dueños")


        # ==========================================
        # INSERTAR DATOS
        # ==========================================

        for dueño in datos:

            sql = """
            INSERT INTO dueños
            VALUES (%s, %s, %s, %s)
            """

            valores = (
                dueño["id_dueño"],
                dueño["nombre"],
                dueño["telefono"],
                dueño["direccion"]
            )

            cursor.execute(sql, valores)


        conexion.commit()

        print("\n✅ Dueños restaurados correctamente")

        registrar_log("Se restauraron dueños desde JSON")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# RESTAURAR MASCOTAS DESDE JSON
# ==========================================

def restaurar_mascotas_json():

    try:

        with open(
            "json/mascotas.json",
            "r",
            encoding="utf-8"
        ) as archivo:

            datos = json.load(archivo)


        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("TRUNCATE TABLE mascotas")


        for mascota in datos:

            sql = """
            INSERT INTO mascotas
            VALUES (%s, %s, %s, %s, %s, %s)
            """

            valores = (
                mascota["id_mascota"],
                mascota["nombre"],
                mascota["especie"],
                mascota["raza"],
                mascota["edad"],
                mascota["id_dueño"]
            )

            cursor.execute(sql, valores)


        conexion.commit()

        print("\n✅ Mascotas restauradas correctamente")

        registrar_log("Se restauraron mascotas desde JSON")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# RESTAURAR CONSULTAS DESDE JSON
# ==========================================

def restaurar_consultas_json():

    try:

        with open(
            "json/consultas.json",
            "r",
            encoding="utf-8"
        ) as archivo:

            datos = json.load(archivo)


        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("TRUNCATE TABLE consultas")


        for consulta in datos:

            sql = """
            INSERT INTO consultas
            VALUES (%s, %s, %s, %s, %s)
            """

            valores = (
                consulta["id_consulta"],
                consulta["motivo"],
                consulta["fecha"],
                consulta["tratamiento"],
                consulta["id_mascota"]
            )

            cursor.execute(sql, valores)


        conexion.commit()

        print("\n✅ Consultas restauradas correctamente")

        registrar_log("Se restauraron consultas desde JSON")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()