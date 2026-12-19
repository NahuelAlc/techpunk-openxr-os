# TechPunk OpenXR OS

**Plataforma modular para visores de realidad extendida · Prueba de concepto**

Queremos que un desarrollador pueda sustituir un módulo del visor y saber qué cambia antes de conectar el dispositivo. Este primer prototipo describe componentes simulados, valida sus parámetros y compara dos configuraciones de hardware.

**Alcance actual.** El repositorio incluye herramientas de consola en Python. El sistema operativo instalable, los controladores y la integración con un entorno de ejecución OpenXR siguen pendientes. Los ejemplos no modifican el visor.

## Cambiar una cámara simulada

Compara el [visor de referencia](ejemplos/visor.json) con una [segunda configuración](ejemplos/visor-1080p.json). Ambas incluyen dos pantallas, una cámara y una unidad de medición inercial. Solo cambia la cámara.

Con Python 3.12 y su biblioteca estándar, ejecuta desde la raíz del proyecto.

```sh
python validar.py ejemplos/visor.json
python comparar.py ejemplos/visor.json ejemplos/visor-1080p.json
python -m unittest discover -s pruebas
```

El primer comando valida cuatro módulos. El segundo identifica un único cambio en el módulo `cam-0` y muestra los pares de valores en formato JSON.

| Parámetro de la cámara | Antes | Después |
| --- | ---: | ---: |
| Anchura | 1280 px | 1920 px |
| Altura | 720 px | 1080 px |
| Frecuencia | 60 Hz | 30 Hz |

La nueva imagen contiene 2,25 veces más píxeles por fotograma y llega con la mitad de frecuencia. En estas condiciones, el número de píxeles por segundo aumenta un 12,5 %. Esta cuenta no incorpora compresión ni sobrecarga de transporte.

## Formato experimental

- `schema` identifica la versión del manifiesto. La única versión admitida es 1 y `simulacion` debe ser `true`.
- El [validador](validar.py) comprueba identificadores únicos, tipos de módulo admitidos y frecuencias enteras positivas. Las cámaras y pantallas requieren además anchura y altura en píxeles.
- El [comparador](comparar.py) asocia los módulos por identificador. Distingue altas, retiradas, sustituciones de tipo y cambios de parámetros. Reordenar la lista por sí solo no genera diferencias.

El manifiesto es un formato experimental del proyecto. La validación no certifica compatibilidad con OpenXR ni mide el rendimiento de hardware físico.

## Siguiente hito

Añadir perfiles de calibración con procedencia y unidades explícitas. Ante un cambio de resolución, la herramienta deberá indicar si existe un perfil para el nuevo modo antes de utilizarlo en una escena de prueba. Después se evaluará la integración de los módulos simulados con un entorno de ejecución de escritorio.
