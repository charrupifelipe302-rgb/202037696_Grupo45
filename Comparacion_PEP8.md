# Comparación de código antes y después de PEP 8

## 1. Escenario 5: Control de voltaje del banco de baterías

### Código original

```python
voltios=22.0
chequeo_baterias= True
while chequeo_baterias:

 if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Apertura física del circuito.")
        chequeo_baterias = False

 elif voltios < 21:
        print("Protección: Corte de carga no prioritaria.")
        corte_baja = True
        voltios += 1.0

 elif voltios >= 21 and voltios <= 26.0:
        print("Protección: Sistema operativo en flotación segura.")
        corte_baja = False
        banco_saturado = False
        voltios += 0.2
else:
        print("Protección: Disipador térmico activado.")
        banco_saturado = True
        voltios -= 1.5

# CÓDIGO CORREGIDO (DESPUÉS DE PEP 8)

# Escenario 5: Control de voltaje del banco de baterías

voltios = 22.0
chequeo_baterias = True
corte_baja = False
banco_saturado = False

while chequeo_baterias:
    if voltios > 30:
        print("PELIGRO: Sobretensión extrema.")
        chequeo_baterias = False

    elif voltios < 21:
        print("Protección: Corte de carga no prioritaria.")
        corte_baja = True
        voltios += 1.0

    elif 21 <= voltios <= 26.0:
        print("Protección: Sistema operativo en flotación segura.")
        corte_baja = False
        banco_saturado = False
        voltios += 0.2

    else:
        print("Protección: Disipador térmico activado.")
        banco_saturado = True
        voltios -= 1.5

## 2. Escenario 3: Medidor de flujo ultrasónico TUF-2000M

### 2.1 Código original (antes de PEP 8)

El siguiente código corresponde a la versión original, que presenta errores en la estructura del diccionario Modbus.

```python
# ESCENARIO 3: Copie exactamente este bloque para auditar

modbus_tuf = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x01": {"unit": "L/min"},  # DESTRUYE EL REGISTRO ANTERIOR POR DUPLICIDAD
    "0x03": {"unit": "m/s" "multiplier": 0.01, "modbus_type": "Input",  # LLAVE SIN CERRAR Y FALTA COMA
    "0x09": ["unit", "m3", "multiplier", 1.0, "modbus_type", "Holding"]  # REEMPLAZADO POR LISTA PLANAR
}
```

### 2.2 Código corregido y organizado según PEP 8

Se presenta la versión corregida que conserva los registros, unidades, multiplicadores y tipos Modbus del programa actual.

```python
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
        print(
            "Multiplicador:",
            datos.get("multiplier", "No definido")
        )
        print(
            "Tipo Modbus:",
            datos.get("modbus_type", "No definido")
        )
    else:
        print("\nError controlado: registro no encontrado.")
        print("Use 0x01, 0x03, 0x09 o un nombre valido.")
```

### 2.3 Comparación de los cambios

| Código original | Código organizado |
|---|---|
| Registro `0x01` duplicado | Registros únicos |
| Falta una coma en `0x03` | Separación correcta de elementos |
| Registro `0x09` como lista | Registro `0x09` como diccionario |
| Estructura desorganizada | Sangría de cuatro espacios |
| Líneas extensas | Instrucciones divididas cuando es necesario |

### 2.4 Conclusión

La organización del código siguiendo las recomendaciones PEP 8 facilita su lectura, comprensión y mantenimiento. Además, la corrección de la estructura del diccionario permite representar adecuadamente los registros del medidor ultrasónico TUF-2000M.
