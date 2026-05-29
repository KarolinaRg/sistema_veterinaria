# ==========================================
# SISTEMA DE GESTIÓN VETERINARIA
# ==========================================

# Importamos CRUD de mascotas
from crud.crud_mascotas import *

# Importamos CRUD de consultas
from crud.crud_consultas import *

# Importamos CRUD de dueños
from crud.crud_dueños import *

# Importamos funciones JSON
from json_manager import *

# Importamos truncate
from truncate_manager import *

# Importamos conexión
from db import obtener_conexion

# Importamos logger
from logger import *


# ==========================================
# FUNCIÓN MENÚ PRINCIPAL
# ==========================================

def menu():

    while True:

        print("\n")
        print("╔══════════════════════════════════════╗")
        print("║      🐾 VETERINARIA PATITAS 🐾      ║")
        print("╠══════════════════════════════════════╣")
        print("║ 1. Gestión de Dueños                ║")
        print("║ 2. Gestión de Mascotas              ║")
        print("║ 3. Gestión de Consultas             ║")
        print("║ 4. Generar respaldos JSON           ║")
        print("║ 5. Restaurar respaldos              ║")
        print("║ 6. Ver historial                    ║")
        print("║ 7. Truncar tablas                   ║")
        print("║ 8. Salir                            ║")
        print("╚══════════════════════════════════════╝")

        opcion = input("Seleccione una opción: ")


        # ==================================
        # MÓDULO DE DUEÑOS
        # ==================================

        if opcion == "1":

            while True:

                print("\n")
                print("╔════════════════════════╗")
                print("║    🐶 CRUD DUEÑOS     ║")
                print("╠════════════════════════╣")
                print("║ 1. Registrar dueño    ║")
                print("║ 2. Mostrar dueños     ║")
                print("║ 3. Editar dueño       ║")
                print("║ 4. Eliminar dueño     ║")
                print("║ 5. Volver             ║")
                print("╚════════════════════════╝")

                opcion_dueños = input("Seleccione una opción: ")


                if opcion_dueños == "1":

                    registrar_dueño()


                elif opcion_dueños == "2":

                    mostrar_dueños()


                elif opcion_dueños == "3":

                    editar_dueño()


                elif opcion_dueños == "4":

                    eliminar_dueño()


                elif opcion_dueños == "5":

                    break


                else:

                    print("\n❌ Opción inválida")


        # ==================================
        # MÓDULO MASCOTAS
        # ==================================

        elif opcion == "2":

            while True:

                print("\n")
                print("╔════════════════════════╗")
                print("║   🐱 CRUD MASCOTAS    ║")
                print("╠════════════════════════╣")
                print("║ 1. Registrar mascota  ║")
                print("║ 2. Mostrar mascotas   ║")
                print("║ 3. Volver             ║")
                print("╚════════════════════════╝")

                opcion_mascotas = input("Seleccione una opción: ")


                if opcion_mascotas == "1":

                    registrar_mascota()


                elif opcion_mascotas == "2":

                    mostrar_mascotas()


                elif opcion_mascotas == "3":

                    break


                else:

                    print("\n❌ Opción inválida")


        # ==================================
        # MÓDULO CONSULTAS
        # ==================================

        elif opcion == "3":

            while True:

                print("\n")
                print("╔════════════════════════╗")
                print("║   🩺 CRUD CONSULTAS   ║")
                print("╠════════════════════════╣")
                print("║ 1. Registrar consulta ║")
                print("║ 2. Mostrar consultas  ║")
                print("║ 3. Volver             ║")
                print("╚════════════════════════╝")

                opcion_consultas = input("Seleccione una opción: ")


                if opcion_consultas == "1":

                    registrar_consulta()


                elif opcion_consultas == "2":

                    mostrar_consultas()


                elif opcion_consultas == "3":

                    break


                else:

                    print("\n❌ Opción inválida")


        # ==================================
        # RESPALDOS JSON
        # ==================================

        elif opcion == "4":

            print("\n💾 GENERANDO RESPALDOS JSON...")

            exportar_dueños_json()
            exportar_mascotas_json()
            exportar_consultas_json()

            print("\n✅ Todos los respaldos fueron generados")


        # ==================================
        # RESTAURAR RESPALDOS
        # ==================================

        elif opcion == "5":

            print("\n♻️ RESTAURANDO RESPALDOS JSON...")

            restaurar_dueños_json()
            restaurar_mascotas_json()
            restaurar_consultas_json()

            print("\n✅ Todos los respaldos fueron restaurados")


        # ==================================
        # HISTORIAL
        # ==================================

        elif opcion == "6":

            mostrar_historial()

            registrar_log("Se consultó el historial")


        # ==================================
        # TRUNCAR TABLAS
        # ==================================

        elif opcion == "7":

            while True:

                print("\n")
                print("╔════════════════════════╗")
                print("║    🗑️ TRUNCAR TABLAS  ║")
                print("╠════════════════════════╣")
                print("║ 1. Truncar dueños     ║")
                print("║ 2. Truncar mascotas   ║")
                print("║ 3. Truncar consultas  ║")
                print("║ 4. Volver             ║")
                print("╚════════════════════════╝")

                opcion_truncate = input("Seleccione una opción: ")


                if opcion_truncate == "1":

                    truncar_dueños()


                elif opcion_truncate == "2":

                    truncar_mascotas()


                elif opcion_truncate == "3":

                    truncar_consultas()


                elif opcion_truncate == "4":

                    break


                else:

                    print("\n❌ Opción inválida")


        # ==================================
        # SALIR
        # ==================================

        elif opcion == "8":

            print("\n👋 Gracias por usar el sistema")

            registrar_log("El usuario salió del sistema")

            break


        # ==================================
        # OPCIÓN INVÁLIDA
        # ==================================

        else:

            print("\n❌ Opción inválida")

            registrar_log("El usuario ingresó una opción inválida")


# ==========================================
# INICIO DEL SISTEMA
# ==========================================

print("🐾 SISTEMA VETERINARIA 🐾")

conexion = obtener_conexion()

if conexion:

    print("✅ Conexión exitosa con MySQL")

    registrar_log("El sistema inició correctamente")

    menu()