# ==========================================
# TRUNCAR TABLAS DEL SISTEMA
# ==========================================

# Importamos conexión
from db import obtener_conexion

# Importamos logger
from logger import registrar_log


# ==========================================
# TRUNCAR TABLA DUEÑOS
# ==========================================

def truncar_dueños():

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = "DELETE FROM dueños"

        cursor.execute(sql)

        conexion.commit()

        print("\n🗑️ Tabla dueños vaciada correctamente")

        registrar_log("Se vació la tabla dueños")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# TRUNCAR TABLA MASCOTAS
# ==========================================

def truncar_mascotas():

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = "DELETE FROM mascotas"

        cursor.execute(sql)

        conexion.commit()

        print("\n🗑️ Tabla mascotas vaciada correctamente")

        registrar_log("Se vació la tabla mascotas")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# TRUNCAR TABLA CONSULTAS
# ==========================================

def truncar_consultas():

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = "DELETE FROM consultas"

        cursor.execute(sql)

        conexion.commit()

        print("\n🗑️ Tabla consultas vaciada correctamente")

        registrar_log("Se vació la tabla consultas")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()