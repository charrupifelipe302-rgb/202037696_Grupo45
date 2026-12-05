"""Programa principal que integra los módulos de Tarea 2 y Tarea 3."""

from Tarea_2_Control_Baterias.control_caudal import ejecutar_control_caudal
from Tarea_3_Medidor_TUF2000M.sensor_bme680 import ejecutar_consulta_bme680


def mostrar_menu():
    """Muestra las opciones disponibles del sistema integrado."""
    while True:
        print("\n========== SISTEMA INTEGRADO ==========")
        print("1. Control del caudalímetro FMG71B (Tarea 2)")
        print("2. Consulta de registros BME680 (Tarea 3)")
        print("3. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            ejecutar_control_caudal()
        elif opcion == "2":
            ejecutar_consulta_bme680()
        elif opcion == "3":
            print("Cerrando el sistema integrado.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    mostrar_menu()
