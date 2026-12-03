# ESCENARIO 3: Medidor de Flujo Ultrasónico TUF-2000M

modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

# Nombres asociados a cada registro
nombres = {
    "caudal": "0x01",
    "velocidad": "0x03",
    "totalizador": "0x09"
}

# Control numerico de consultas
MAX_CONSULTAS = 10
consultas = 0

print("======================================")
print(" CONSULTA SEGURA - MEDIDOR TUF-2000M")
print("======================================")
print("Registros: caudal, velocidad, totalizador")
print("Escriba 'salir' para terminar.")
print("Maximo de consultas:", MAX_CONSULTAS)

while consultas < MAX_CONSULTAS:
    entrada = input(
        "\nIngrese direccion hexadecimal o nombre: "
    ).strip().lower()

    if entrada == "salir":
        print("Consulta finalizada por el usuario.")
        break

    # Limitar la longitud de la entrada
    if len(entrada) > 20:
        print("Error: entrada demasiado larga.")
        consultas += 1
        continue

    # Convertir el nombre a su direccion
    direccion = nombres.get(entrada, entrada)

    # Buscar el registro de forma segura
    datos = modbus_tuf.get(direccion)

    if datos is not None:
        print("\n--- REGISTRO ENCONTRADO ---")
        print("Direccion:", direccion)
        print("Unidad:", datos.get("unit", "No definida"))
        print("Multiplicador:",
              datos.get("multiplier", "No definido"))
        print("Tipo Modbus:",
              datos.get("modbus_type", "No definido"))
    else:
        print("\nError controlado: registro no encontrado.")
        print("Use 0x01, 0x03, 0x09 o un nombre valido.")
