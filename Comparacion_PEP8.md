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
