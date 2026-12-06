

from Tarea_2_Control_Baterias.control_caudal import (
    ejecutar_control_caudal,
)
from Tarea_3_Medidor_TUF2000M.sensor_bme680 import (
    ejecutar_consulta_bme680,
)
from Tarea_2_sistema_bombeo_hidroelectrico import (
    ejecutar_bombeo_hidroelectrico,
)
from controlador_carga_fotovoltaica import (
    ejecutar_control_fotovoltaico,
)
from histeresis_presion_hidraulica import (
    ejecutar_histeresis_hidraulica,
)
from integracion_codigo_tarea2_y_tarea3 import (
    ejecutar_sistema_integrado,
    mppt_phocos,
)


def mostrar_menu():
    """Muestra las opciones del sistema integrado del Grupo 45."""

    while True:
        print("\n========== SISTEMA INTEGRADO GRUPO 45 ==========")
        print("1. Control del caudalimetro FMG71B")
        print("2. Consulta de registros BME680")
        print("3. Sistema de bombeo hidroelectrico")
        print("4. Controlador solar fotovoltaico")
        print("5. Diagnostico de histeresis hidraulica")
        print("6. Integracion Phocos MPPT y control de nivel")
        print("7. Salir")

        opcion = input("\nSeleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_control_caudal()
        elif opcion == "2":
            ejecutar_consulta_bme680()
        elif opcion == "3":
            ejecutar_bombeo_hidroelectrico()
        elif opcion == "4":
            ejecutar_control_fotovoltaico()
        elif opcion == "5":
            ejecutar_histeresis_hidraulica()
        elif opcion == "6":
            ejecutar_sistema_integrado(mppt_phocos)
        elif opcion == "7":
            print("Cerrando el sistema integrado.")
            break
        else:
            print("Opcion no valida. Intente nuevamente.")


if __name__ == "__main__":
    mostrar_menu()
