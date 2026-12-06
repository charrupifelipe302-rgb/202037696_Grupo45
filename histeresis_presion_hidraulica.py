
import time

# Historial inicial de presion en bar.
historico_presion_bar = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000


def verificar_cambios_histeresis(lectura_actual: float) -> None:
    """Registra la presion y muestra su estado."""

    historico_presion_bar.append(lectura_actual)

    if lectura_actual > 5.0:
        print("Presion alta")
    else:
        print("Presion estable")


def ejecutar_histeresis_hidraulica():
    """Ejecuta la prueba de histeresis y mide su tiempo."""

    lectura_prueba = 5.2

    print("\n--- DIAGNOSTICO DE HISTÉRESIS HIDRAULICA ---")

    inicio = time.perf_counter_ns()
    verificar_cambios_histeresis(lectura_prueba)
    fin = time.perf_counter_ns()

    tiempo_ns = fin - inicio
    tiempo_us = tiempo_ns / 1000.0
    tiempo_ms = tiempo_ns / 1_000_000.0

    print("\nResultados de rendimiento de CPU:")
    print(f"- {tiempo_ns} nanosegundos")
    print(f"- {tiempo_us:.2f} microsegundos (us)")
    print(f"- {tiempo_ms:.4f} milisegundos (ms)")
    print(
        "Registros almacenados:",
        len(historico_presion_bar)
    )


if __name__ == "__main__":
    ejecutar_histeresis_hidraulica()
