## 3. Escenario 5: Control de voltaje del banco de baterías

### 3.1 Código original (antes de PEP 8)

El siguiente código corresponde a la versión original del escenario de control de voltaje del banco de baterías.

```python
# ESCENARIO 5: Copie exactamente este bloque para auditar

while chequeo_baterias:
    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False

    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0

    elif voltios >= 21 and voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2

    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5
```

### 3.2 Código corregido y organizado según PEP 8

Esta versión corresponde al código que se ha organizado en el repositorio, conservando sus condiciones y variables actuales.

```python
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
```

### 3.3 Comparación de los cambios

| Código original | Código organizado |
|---|---|
| Espacios inconsistentes | Espacios adecuados alrededor de operadores |
| Condición extensa: `voltios >= 21 and voltios <= 27.5` | Condición simplificada: `21 <= voltios <= 26.0` |
| No inicializa todas las variables en el fragmento | Se inicializan las variables utilizadas |
| Mensajes de salida menos descriptivos | Mensajes organizados y uniformes |
| Estructura básica de condicionales | Indentación uniforme de cuatro espacios |
| No se muestran estados de corte y saturación | Se incluyen `corte_baja` y `banco_saturado` |

### 3.4 Conclusión

La organización del código siguiendo las recomendaciones PEP 8 permite mejorar la legibilidad, estructura y mantenimiento del programa de control de voltaje del banco de baterías. Se organizaron las variables, las condiciones y la indentación para facilitar su comprensión. También se identificaron diferencias entre la versión original y la versión actual, especialmente en el límite de voltaje de flotación y en las variables de control utilizadas.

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

TAREA 4

## 4. Escenario 3: Monitoreo de Histeresis en Presion Hidraulica

### 4.1 Código original (antes de PEP 8)

El siguiente código corresponde a la versión original del escenario de monitoreo de histéresis en presión hidráulica.

```python
# Escenario 3: Monitoreo de Histeresis en Presion Hidraulica

historico_presion_bar = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000

def verificar_cambios_histeresis(lectura_actual):
    global historico_presion_bar

    copia_memoria = historico_presion_bar.copy()
    copia_memoria.append(lectura_actual)

    if lectura_actual > 5.0:
        print("Presion alta")
        historico_presion_bar = copia_memoria
    else:
        print("Presion estable")
        historico_presion_bar = copia_memoria
```

### 4.2 Código corregido y optimizado (después de PEP 8)

El siguiente código presenta la versión optimizada, eliminando la copia innecesaria de la lista y aplicando una estructura organizada según PEP 8.

```python
# Escenario 3: Monitoreo de Histeresis en Presion Hidraulica

historico_presion_bar = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000


def verificar_cambios_histeresis(lectura_actual):
    """Verifica los cambios de presion hidraulica."""

    historico_presion_bar.append(lectura_actual)

    if lectura_actual > 5.0:
        print("Presion alta")
    else:
        print("Presion estable")
```

### 4.3 Comparación de los cambios

| Código original | Código corregido y optimizado |
|---|---|
| Copia toda la lista mediante `.copy()` | Agrega directamente mediante `.append()` |
| Utiliza una variable auxiliar `copia_memoria` | Elimina la copia auxiliar |
| Reasigna la lista completa | Modifica directamente el historial |
| No contiene descripción de la función | Incluye un docstring descriptivo |
| Realiza operaciones adicionales de memoria | Reduce operaciones innecesarias |
| Organización básica | Indentación y separación según PEP 8 |

### 4.4 Resultados de rendimiento

| Medición | Resultado |
|---|---:|
| Código original | 0.024615 ms |
| Código optimizado | 0.000260 ms |
| Reducción del tiempo | 98.94 % |

### 4.5 Conclusión

La optimización del algoritmo de monitoreo de histéresis permitió mejorar el rendimiento mediante la eliminación de copias innecesarias de la lista de presiones. La utilización directa del método append() redujo el tiempo de procesamiento y el uso de memoria. Asimismo, la aplicación de las recomendaciones PEP 8 mejoró la organización, legibilidad y mantenimiento del código, facilitando su utilización en aplicaciones de automatización industrial.
