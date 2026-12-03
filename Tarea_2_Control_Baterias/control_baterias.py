# Escenario 5: Control de voltaje del banco de baterias

voltios = 22.0
chequeo_baterias = True
corte_baja = False
banco_saturado = False

while chequeo_baterias:
    if voltios > 30:
        print("PELIGRO: Sobretension extrema.")
        chequeo_baterias = False

    elif voltios < 21:
        print("Proteccion: Corte de carga no prioritaria.")
        corte_baja = True
        voltios += 1.0

    elif 21 <= voltios <= 26:
        print("Sistema operativo en flotacion segura.")
        corte_baja = False
        banco_saturado = False
        voltios += 0.2

    else:
        print("Proteccion: Disipador termico activado.")
        banco_saturado = True
        voltios -= 1.5
