# Proyecto Tarea 5 - Lenguajes Interpretados

**Universidad Nacional Abierta y a Distancia (UNAD)**

**Código:** 202037696  
**Grupo:** 45

## 1. Descripción del proyecto

Este repositorio reúne los desarrollos de programación realizados durante el curso Lenguajes Interpretados, utilizando Python y GitHub.

El proyecto comprende la integración de módulos de software, organización de diccionarios de datos, optimización de algoritmos y normalización del código bajo el estándar PEP 8.

Como resultado de la integración, se desarrolló un sistema principal que permite ejecutar diferentes módulos mediante un menú de opciones.

## 2. Integrantes

- Daniel Felipe Charrupi Velasco.
- Jonathan Martinez Diaz.
- Juan Sebastian Collazos.

## 3. Módulos del sistema integrado

El programa principal `main.py` permite ejecutar los siguientes seis módulos:

1. **Control del caudalímetro FMG71B:** simula el monitoreo y control del caudal, incluyendo ajustes ante variaciones del flujo.
2. **Consulta de registros BME680:** permite consultar registros del sensor mediante direcciones o nombres.
3. **Sistema de bombeo hidroeléctrico:** simula el monitoreo del nivel del tanque y las acciones de control de la bomba.
4. **Controlador solar fotovoltaico:** organiza y consulta información de los componentes del sistema solar.
5. **Diagnóstico de histéresis hidráulica:** registra lecturas de presión y presenta resultados de rendimiento computacional.
6. **Integración Phocos MPPT y control de nivel:** integra el diccionario del controlador solar Phocos con el monitoreo del nivel del tanque y el control del relé de carga.

## 4. Organización del repositorio

- `main.py`: programa principal y menú de integración.
- `Tarea_2_Control_Baterias/`: módulos correspondientes a los desarrollos de control.
- `Tarea_3_Medidor_TUF2000M/`: módulos de consulta y manejo de registros.
- `Tarea_4_Optimizacion_Histeresis/`: archivos correspondientes a la optimización de histéresis.
- `Tarea_2_sistema_bombeo_hidroelectrico.py`: simulación del sistema de bombeo.
- `controlador_carga_fotovoltaica.py`: controlador solar fotovoltaico.
- `histeresis_presion_hidraulica.py`: diagnóstico de histéresis hidráulica.
- `integracion_codigo_tarea2_y_tarea3.py`: integración del diccionario Phocos MPPT con el control de nivel.
- `Comparacion_PEP8.md`: documentación de comparación de estilo de código.
- `.gitignore`: exclusión de archivos temporales y compilados.

## 5. Herramientas utilizadas

- Python 3.
- Git.
- GitHub.
- Google Colab.
- Pycodestyle.

## 6. Instrucciones de ejecución

Para ejecutar el sistema integrado:

1. Descargar o clonar el repositorio.
2. Abrir una terminal en la carpeta principal del proyecto.
3. Ejecutar el siguiente comando:

```bash
python main.py
```

4. Seleccionar la opción correspondiente al módulo que se desea ejecutar.
5. Para finalizar, seleccionar la opción 7 (Salir).

## 7. Verificación y calidad del código

Se realizaron pruebas de ejecución de los seis módulos desde el programa principal.

También se verificó la sintaxis mediante `compileall` y se realizó una auditoría de estilo con `pycodestyle`, obteniendo cero observaciones en la revisión global.

## 8. Organización académica

- **Tarea 2:** simulación de lógica de control.
- **Tarea 3:** mapeo de datasheet a diccionarios.
- **Tarea 4:** optimización y prácticas simuladas.
- **Tarea 5:** integración y sustentación del proyecto.