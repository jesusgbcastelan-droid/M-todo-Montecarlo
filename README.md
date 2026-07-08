# Método de Montecarlo

## Descripción

Este proyecto contiene ejemplos y documentación completa sobre el **Método de Montecarlo**, una técnica de simulación y análisis numérico que utiliza números aleatorios para resolver problemas matemáticos y físicos.

## Contenido del Proyecto

- **montecarlo_ejemplo.py**: Programa Python que implementa el método de Montecarlo estimando el valor de Pi
- **METODO_MONTECARLO.md**: Documentación detallada con explicación completa, fórmulas, tablas y ejemplos
- **resultado_montecarlo.png**: Visualización del método (generada al ejecutar el programa)
- **convergencia_montecarlo.png**: Gráficos de convergencia (generada al ejecutar el programa)

## Características del Programa

### Ejemplo Práctico: Estimación de Pi
El programa implementa el clásico ejemplo de estimación de Pi mediante:

1. **Generación de puntos aleatorios** en un cuadrado unitario
2. **Verificación** de si los puntos caen dentro de un círculo inscrito
3. **Cálculo** de la razón entre puntos dentro y total
4. **Estimación de Pi** usando la fórmula: π ≈ 4 × (puntos_dentro / puntos_totales)

### Funcionalidades

- ✅ Estimación de Pi con precisión ajustable
- ✅ Visualización gráfica del método
- ✅ Análisis de convergencia
- ✅ Generación de gráficos y estadísticas

## Requisitos

```
python >= 3.7
matplotlib
```

## Instalación

1. Asegúrate de tener Python instalado
2. Instala matplotlib:
```bash
pip install matplotlib
```

## Uso

Ejecuta el programa desde la línea de comandos:

```bash
python montecarlo_ejemplo.py
```

El programa:
1. Genera 100,000 puntos aleatorios
2. Estima el valor de Pi
3. Muestra resultados en consola
4. Genera una visualización interactiva
5. Analiza la convergencia con diferentes cantidades de puntos
6. Guarda las imágenes en la carpeta

## Ejemplo de Salida

```
============================================================
MÉTODO DE MONTECARLO: ESTIMACIÓN DE PI
============================================================

Generando 100000 puntos aleatorios...

Resultados:
  Pi Estimado: 3.14236000
  Pi Real:     3.14159265
  Error:       0.00076735
  Puntos dentro del círculo: 78559
  Puntos fuera del círculo:  21441

Generando visualización...
```

## Conceptos Principales

### ¿Qué es el Método de Montecarlo?

El método de Montecarlo es una técnica computacional que utiliza muestreo aleatorio para:
- Estimar integrales
- Resolver ecuaciones
- Simular sistemas complejos
- Modelar incertidumbre

### Aplicaciones

- 🎮 Simulaciones de videojuegos
- 💰 Análisis financiero y riesgo
- 🔬 Física de partículas
- 🏗️ Ingeniería civil
- 📊 Estadística y análisis de datos
- 🤖 Machine Learning

## Para más información

Ver el archivo **METODO_MONTECARLO.md** para una explicación matemática detallada con fórmulas, ejemplos y tablas.

## Autor

Proyecto educativo sobre métodos numéricos

## Licencia

Este proyecto es de código abierto y está disponible para fines educativos.
