
def ejecutar_bombeo_hidroelectrico():
    """Simula el monitoreo y control del nivel de un tanque."""

    nivel = 10
    max_ciclos = 20

    print("\nINICIO DEL MONITOREO DE NIVEL")
    print("==========================================")

    for ciclo in range(1, max_ciclos + 1):
        print(
            f"[Iteración {ciclo:02d}/{max_ciclos}] "
            f"Nivel: {nivel}%",
            end=" | "
        )

        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            print(
                ">> Descarte activado: "
                f"Condición crítica en el ciclo {ciclo}"
            )
            break

        elif nivel < 15:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5

        elif 15 <= nivel <= 85:
            print("Control: Operación hidráulica normal")
            nivel += 2

        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4

    else:
        print("==========================================")
        print(
            f"Proceso completado: "
            f"Se ejecutaron {max_ciclos} iteraciones exitosamente."
        )

    print("==========================================")
    print(f"Nivel final del tanque: {nivel}%")


if __name__ == "__main__":
    ejecutar_bombeo_hidroelectrico()
