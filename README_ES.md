# DataDoubleSlit

*Quantum‑Inspired Data Interference Simulator*

`DataDoubleSlit` es una biblioteca ligera en Python que implementa una analogía del experimento de la doble rendija aplicada a datos.  El objetivo es ayudar a visualizar y medir cómo dos interpretaciones o rutas paralelas de un mismo input pueden interferir entre sí antes de que se tome una decisión.

Este proyecto nace de la intuición de que, así como un fotón puede comportarse como onda o partícula dependiendo del experimento, un dato puede tener múltiples representaciones activas (literal, contextual, semántica) hasta que se **colapsa** a una salida concreta.  Medir la interferencia entre esas representaciones ayuda a reducir el ruido, optimizar el enrutamiento y mejorar la eficiencia de los sistemas de IA.

## Características

- Interfaz simple en una sola clase (`DataDoubleSlit`), con retorno tipado.
- Funciona tanto con cadenas de texto como con listas/vectores numéricos.
- Cálculo del patrón de interferencia y de la intensidad a lo largo de una “pantalla” virtual.
- `interference_score` normalizado para cuantificar la fuerza de la interferencia (1.0 = máxima construcción, 0.0 = mínima).
- Opción para generar posiciones de colapso aleatorias si se desea simular la observación.
- Opción para guardar una figura PNG del patrón si está instalada `matplotlib`.
- Sin dependencias pesadas: sólo `numpy` es obligatorio.

## Instalación

1. Clona este repositorio o descarga los archivos.
2. Asegúrate de tener Python 3.8 o superior.
3. Instala las dependencias mínimas:

```bash
pip install numpy
# Para gráficos (opcional)
pip install matplotlib
```

## Uso básico

```python
from datadoubleslit import DataDoubleSlit

tool = DataDoubleSlit(screen_size=400)
result = tool.run(
    data="quiero construir una matrix funcional auto‑dependiente",  # o lista/np.ndarray
    slit_separation=2.0,
    observe=True,    # genera posiciones de colapso
    plot=True        # guarda el gráfico si hay matplotlib
)

print(f"Interference score: {result.interference_score:.3f}")
if result.collapse_positions:
    print(f"Muestras de colapso: {result.collapse_positions[:5]}...")
if result.visualization_path:
    print(f"Gráfico guardado en: {result.visualization_path}")
```

El parámetro `data` puede ser:

* Una `str`, que se convertirá determinísticamente en una función seno basada en un hash del texto.
* Una `list` o `numpy.ndarray` de valores numéricos que se interpretará como señal de amplitud.

## Organización del código

| Archivo | Descripción |
| --- | --- |
| `datadoubleslit.py` | Implementación principal del simulador y la clase de resultados. |
| `README.md` | Esta guía de uso. |
| `LICENSE` | Licencia MIT que permite usar, modificar y distribuir el software libremente. |

## Roadmap

1. Añadir ejemplos en forma de notebooks (`examples/`) para casos de uso avanzados como análisis de prompts, coherencia multi‑agente y demostraciones educativas.
2. Permitir configurar formas de onda personalizadas y distintos perfiles de rendijas.
3. Integrar con frameworks de IA para que pueda usarse como paso previo al enrutamiento de tareas.

## Contribuciones

Las contribuciones son bienvenidas.  Por favor, abre un issue para cualquier bug o propuesta de mejora o envía un Pull Request.

## Licencia

Este proyecto se distribuye bajo la licencia MIT; consulta `LICENSE` para detalles.
