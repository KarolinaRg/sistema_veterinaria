# ==========================================
# CRUD DE DUEÑOS
# ==========================================

# Importamos validaciones
from validators import *

# Importamos conexión
from db import obtener_conexion

# Importamos logger
from logger import registrar_log


# ==========================================
# REGISTRAR DUEÑO
# ==========================================

def registrar_dueño():

    print("\n🐶 REGISTRO DE DUEÑO")

    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    direccion = input("Dirección: ")


    # ==========================================
    # VALIDACIONES
    # ==========================================

    if not validar_texto(nombre):

        print("\n❌ El nombre no puede estar vacío")
        return


    if not validar_telefono(telefono):

        print("\n❌ El teléfono solo debe contener números")
        return


    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = """
        INSERT INTO dueños(nombre, telefono, direccion)
        VALUES (%s, %s, %s)
        """

        valores = (nombre, telefono, direccion)

        cursor.execute(sql, valores)

        conexion.commit()

        print("\n✅ Dueño registrado correctamente")

        registrar_log(f"Se registró un dueño: {nombre}")

    except Exception as error:

        print("\n❌ Error:", error)

    finally:

        cursor.close()
        conexion.close()


# ==========================================
# MOSTRAR DUEÑOS
# ==========================================

def mostrar_dueños():

    print("\n📋 LISTA DE DUEÑOS")

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = "SELECT * FROM dueños"

        cursor.execute(sql)

        resultados = cursor.fetchall()


        for dueño in resultados:

            print(f"""
ID: {dueño[0]}
Nombre: {dueño[1]}
Teléfono: {dueño[2]}
Dirección: {dueño[3]}
-----------------------------
""")


        registrar_log("Se mostraron los dueños")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# EDITAR DUEÑO
# ==========================================

def editar_dueño():

    mostrar_dueños()

    id_dueño = input("\nIngrese el ID del dueño a editar: ")

    nuevo_nombre = input("Nuevo nombre: ")
    nuevo_telefono = input("Nuevo teléfono: ")
    nueva_direccion = input("Nueva dirección: ")


    # ==========================================
    # VALIDACIONES
    # ==========================================

    if not validar_texto(nuevo_nombre):

        print("\n❌ El nombre no puede estar vacío")
        return


    if not validar_telefono(nuevo_telefono):

        print("\n❌ El teléfono solo debe contener números")
        return


    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = """
        UPDATE dueños
        SET nombre = %s,
            telefono = %s,
            direccion = %s
        WHERE id_dueño = %s
        """

        valores = (
            nuevo_nombre,
            nuevo_telefono,
            nueva_direccion,
            id_dueño
        )

        cursor.execute(sql, valores)

        conexion.commit()

        print("\n✅ Dueño actualizado correctamente")

        registrar_log(f"Se actualizó el dueño ID {id_dueño}")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()


# ==========================================
# ELIMINAR DUEÑO
# ==========================================

def eliminar_dueño():

    mostrar_dueños()

    id_dueño = input("\nIngrese el ID del dueño a eliminar: ")

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        sql = "DELETE FROM dueños WHERE id_dueño = %s"

        valores = (id_dueño,)

        cursor.execute(sql, valores)

        conexion.commit()

        print("\n🗑️ Dueño eliminado correctamente")

        registrar_log(f"Se eliminó el dueño ID {id_dueño}")


    except Exception as error:

        print("\n❌ Error:", error)


    finally:

        cursor.close()
        conexion.close()