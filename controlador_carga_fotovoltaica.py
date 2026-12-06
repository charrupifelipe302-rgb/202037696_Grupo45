
# ESCENARIO 5: Controlador de Carga Solar Fotovoltaica
# Módulo Phocos MPPT

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def ejecutar_control_fotovoltaico():
    """Muestra los registros del controlador solar Phocos MPPT."""

    print("\n===== CONTROLADOR SOLAR FOTOVOLTAICO =====")

    for direccion, datos in mppt_phocos.items():
        print(f"\nDirección: {direccion}")
        print(f"Componente: {datos['hardware_source']}")
        print(f"Valor máximo seguro: {datos['max_safe_value']}")
        print(f"Bandera del sistema: {datos['system_flag']}")

    print("\nConsulta finalizada.")


if __name__ == "__main__":
    ejecutar_control_fotovoltaico()
