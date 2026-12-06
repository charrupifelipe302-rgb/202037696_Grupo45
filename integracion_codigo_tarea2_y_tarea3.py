# Integración Tarea 2 (Control de nivel) y Tarea 3
# (Diccionario Phocos MPPT)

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


def ejecutar_sistema_integrado(
    registros_mppt: dict,
    nivel_inicial: float = 50.0,
    max_ciclos: int = 10,
) -> dict:
    """
    Integra el diccionario del controlador Phocos MPPT
    con el bucle de control de nivel, actualizando el
    estado de LOAD_RELAY (registro '0x15') según la bomba.
    """
    if max_ciclos < 1:
        raise ValueError("max_ciclos debe ser mayor o igual a 1.")

    nivel = nivel_inicial
    estado_final = "completado"

    print(" INICIO DEL MONITOREO DE NIVEL Y CONTROL INTEGRADO")
    print("======================================================")
    print(
        f"PV_ARRAY ({registros_mppt['0x10']['system_flag']}) | "
        f"BATTERY ({registros_mppt['0x11']['system_flag']}) | "
        f"LOAD_RELAY inicial ({registros_mppt['0x15']['system_flag']})"
    )
    print("======================================================")

    for ciclo in range(1, max_ciclos + 1):
        print(
            f"[Iteración {ciclo:02d}/{max_ciclos}] "
            f"Nivel: {nivel}%",
            end=" | ",
        )

        if nivel <= 0 or nivel >= 100:
            registros_mppt["0x15"]["system_flag"] = False
            print("ERROR: Falla de lectura del sensor")
            print(
                f">> Descarte activado: Condición crítica "
                f"alcanzada en el ciclo {ciclo}..."
            )
            estado_final = "falla_critica"
            break

        elif nivel < 15:
            registros_mppt["0x15"]["system_flag"] = True
            print(
                "Control: Bomba encendida "
                "(LOAD_RELAY=True) - Nivel bajo"
            )
            nivel += 5

        elif 15 <= nivel <= 85:
            print("Control: Operación hidráulica normal")
            nivel += 2

        else:
            registros_mppt["0x15"]["system_flag"] = False
            print(
                "Control: Bomba apagada "
                "(LOAD_RELAY=False) - Tanque lleno"
            )
            nivel -= 4

    else:
        print("======================================================")
        print(
            f" Proceso completado: Se ejecutaron las "
            f"{max_ciclos} iteraciones exitosas."
        )
        print("======================================================")

    return {
        "nivel_final": nivel,
        "estado": estado_final,
        "load_relay_activo": registros_mppt["0x15"]["system_flag"],
        "mppt_phocos": registros_mppt,
    }


if __name__ == "__main__":
    resultado = ejecutar_sistema_integrado(
        registros_mppt=mppt_phocos,
        nivel_inicial=50.0,
        max_ciclos=10,
    )

    print("\nResumen del sistema integrado:")
    print(f"- Nivel final: {resultado['nivel_final']}%")
    print(f"- Estado del proceso: {resultado['estado']}")
    print(
        f"- Estado final LOAD_RELAY (0x15): "
        f"{resultado['load_relay_activo']}"
    )
