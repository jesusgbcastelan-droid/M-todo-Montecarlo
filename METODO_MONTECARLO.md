# Método de Montecarlo: Guía Completa

## Tabla de Contenidos
1. [Introducción](#introducción)
2. [Historia](#historia)
3. [Conceptos Fundamentales](#conceptos-fundamentales)
4. [Fundamentos Matemáticos](#fundamentos-matemáticos)
5. [Principios Básicos](#principios-básicos)
6. [Tipos de Métodos de Montecarlo](#tipos-de-métodos-de-montecarlo)
7. [Ejemplo Detallado: Estimación de Pi](#ejemplo-detallado-estimación-de-pi)
8. [Análisis de Error y Convergencia](#análisis-de-error-y-convergencia)
9. [Aplicaciones Prácticas](#aplicaciones-prácticas)
10. [Ventajas y Desventajas](#ventajas-y-desventajas)
11. [Casos de Uso](#casos-de-uso)

---

## Introducción

El **Método de Montecarlo** es una técnica computacional que utiliza **muestreo aleatorio repetido** para obtener resultados numéricos. Su nombre proviene de Montecarlo, Mónaco, famoso por su casino y juegos de azar.

### Definición

> **Método de Montecarlo**: Conjunto de algoritmos que resuelven problemas matemáticos mediante la generación de números aleatorios y el análisis estadístico de los resultados obtenidos.

### Características Clave

| Característica | Descripción |
|---|---|
| **Naturaleza** | Método probabilístico y estocástico |
| **Base** | Números aleatorios y estadística |
| **Precisión** | Mejora con más iteraciones |
| **Velocidad** | Relativamente rápido en computadoras |
| **Aplicabilidad** | Amplia gama de problemas matemáticos |
| **Complejidad** | Independiente de la dimensionalidad |

---

## Historia

| Año | Evento |
|---|---|
| **1930s-1940s** | Enrico Fermi usa métodos aleatorios para resolver ecuaciones de difusión |
| **1944** | John von Neumann formaliza el método |
| **1945** | Stanislaw Ulam y Nicholas Metropolis desarrollan el método en Los Álamos |
| **1949** | Se publica el primer artículo sobre Montecarlo |
| **1953** | Metropolis publica el algoritmo MCMC (Markov Chain Monte Carlo) |
| **Años 60+** | Expansión a múltiples disciplinas científicas |

---

## Conceptos Fundamentales

### 1. **Números Aleatorios**

Los números aleatorios son la base del método:

```
Secuencia de números: [0.234, 0.891, 0.456, 0.712, ...]
Propiedades:
  - Uniformemente distribuidos
  - Independientes entre sí
  - No predecibles
```

### 2. **Muestreo**

Proceso de seleccionar valores representativos de una población:

```
Población Total → Muestra Representativa → Análisis Estadístico
```

### 3. **Ley de los Grandes Números**

Fundamental para la validez del método:

$$\lim_{n \to \infty} \frac{1}{n} \sum_{i=1}^{n} X_i = E[X]$$

Donde:
- $n$ = número de muestras
- $X_i$ = valor de la muestra i
- $E[X]$ = valor esperado

---

## Fundamentos Matemáticos

### Estimación de Integrales

La integral definida puede aproximarse como:

$$\int_a^b f(x)dx \approx \frac{b-a}{N} \sum_{i=1}^{N} f(x_i)$$

Donde:
- $N$ = número de muestras
- $x_i$ = puntos aleatorios en $[a, b]$
- $f(x_i)$ = valor de la función en $x_i$

### Teorema del Límite Central

$$\hat{I}_N = \frac{1}{N} \sum_{i=1}^{N} f(X_i) \xrightarrow{d} N\left(\mu, \frac{\sigma^2}{N}\right)$$

Esto garantiza que la estimación converge a la solución verdadera.

### Error Estadístico

El error estándar de la estimación es:

$$\sigma_{\text{error}} = \frac{\sigma_f}{\sqrt{N}}$$

Donde:
- $\sigma_f$ = desviación estándar de $f$
- $N$ = número de muestras

**Implicación**: El error decrece con la raíz cuadrada del número de muestras.

---

## Principios Básicos

### Algoritmo General

```
1. Definir el problema
2. Generar números aleatorios
3. Realizar simulación/cálculo
4. Analizar resultados
5. Repetir hasta convergencia
6. Calcular solución
```

### Pseudocódigo

```pseudocode
función montecarloEstimar(N)
    resultados ← []
    para i = 1 hasta N hacer
        número_aleatorio ← random()
        resultado_i ← procesar(número_aleatorio)
        resultados.agregar(resultado_i)
    fin para
    
    estimación ← promedio(resultados)
    desviación ← std(resultados) / sqrt(N)
    
    retornar (estimación, desviación)
fin función
```

---

## Tipos de Métodos de Montecarlo

### 1. **Montecarlo Directo**

Simula directamente el proceso físico o matemático.

**Ejemplo**: Lanzar dardos a un círculo

### 2. **Cadena de Markov (MCMC)**

Utiliza cadenas de Markov para generar muestras correlacionadas.

**Fórmula**:
$$P(X_{n+1} = j | X_n = i) = p_{ij}$$

**Aplicación**: Muestreo de distribuciones complejas

### 3. **Importancia Sampling**

Muestrea de una distribución instrumental para mejorar eficiencia.

$$\int f(x)dx = \int \frac{f(x)}{g(x)} g(x) dx \approx \frac{1}{N} \sum_{i=1}^{N} \frac{f(x_i)}{g(x_i)}$$

### 4. **Rechazo**

Rechaza muestras que no cumplen criterios específicos.

**Tasa de aceptación**:
$$\text{Aceptación} = \frac{\text{Muestras aceptadas}}{N}$$

### 5. **Variancia Reducida**

Técnicas para reducir la variancia sin aumentar iteraciones.

---

## Ejemplo Detallado: Estimación de Pi y Aplicación Práctica

### Problema del Mundo Real

**Situación**: Imagina que tienes una **piscina circular irregular** en tu casa y necesitas calcular su área. También quieres estimar la **cobertura de WiFi** en una sala circular. ¿Cómo hacerlo sin herramientas de medición profesionales?

**La solución**: ¡Montecarlo!

### Cómo el Método Resuelve el Problema

#### Analogía: "Lanzar Dardos Ciegos"

Imagina un tablero rectangular en la pared con un círculo pintado:
1. Alguien lanza dardos **aleatoriamente** al tablero (con los ojos cerrados)
2. Cuentas cuántos caen **dentro** del círculo
3. Cuantos caen **fuera**

```
Razón = Dardos dentro / Total dardos ≈ Área círculo / Área tablero
```

Esta es exactamente la idea de Montecarlo.

### Aplicación 1: Área de una Piscina Circular

**Escenario Real**:
- Tienes una piscina circular de radio ~5 metros
- Necesitas saber el área para calcular cuánta pintura impermeabilizante necesitas
- No tienes un topógrafo disponible

**Solución Montecarlo**:

```
1. Define un cuadrado que englobe la piscina (10m × 10m)
2. Lanza "puntos aleatorios" (imagina personas en paracaídas cayendo)
3. Cuenta cuántas personas caen EN la piscina (mojadas)
4. Calcula: Área_piscina = (Personas mojadas / Total) × Área_cuadrado
5. Multiplica por el costo por metro cuadrado
```

**Resultado Práctico**:
- Con 10,000 "lanzamientos": Área ≈ 78.5 m² (real: π × 5² ≈ 78.54 m²)
- Costo = 78.5 m² × $50/m² = $3,925

### Aplicación 2: Cobertura de WiFi en una Sala

**Escenario Real**:
- Tienes un router WiFi en la esquina de una sala circular
- Necesitas saber qué porcentaje de la sala tiene buena cobertura
- El router tiene un rango de cobertura de 10 metros

**Solución Montecarlo**:

```
1. Simula 100,000 posiciones aleatorias en la sala
2. Para cada posición, calcula distancia al router
3. Cuenta cuántas están dentro del rango de cobertura
4. Porcentaje = (Posiciones con cobertura / Total) × 100%
```

**Resultado Práctico**:
- Con 100,000 simulaciones: Cobertura ≈ 78.54%
- Conclusión: Necesitas un segundo router para cubrir el 21.46% restante

#### Paso 1: Configuración Geométrica

Considerar:
- Un cuadrado de lado 1: área = 1
- Un círculo de radio 1 inscrito: área = π/4

```
Razón de áreas = (π/4) / 1 = π/4
```

**En términos prácticos**:
- Cuadrado = Sala de 10m × 10m = 100 m²
- Círculo = Cobertura WiFi de radio 5m = área desconocida
- Montecarlo nos dice: área ≈ 78.54 m²

#### Paso 2: Algoritmo

```
1. Generar N puntos aleatorios en [0,1] × [0,1]
2. Contar puntos dentro del círculo: M
3. Estimar: π ≈ 4 × (M / N)
```

**Aplicado a WiFi**:
```
1. Generar N posiciones aleatorias en la sala
2. Contar posiciones con señal fuerte: M
3. Cobertura ≈ 100% × (M / N)
```

#### Paso 3: Fórmula Matemática

$$\pi \approx 4 \times \frac{\text{Puntos dentro del círculo}}{\text{Total de puntos}}$$

**Fórmula General (cualquier problema)**:

$$\text{Área desconocida} \approx \text{Área contenedor} \times \frac{\text{Puntos dentro}}{\text{Total puntos}}$$

O más formalmente:

$$\pi \approx 4 \times \frac{\sum_{i=1}^{N} I(\sqrt{x_i^2 + y_i^2} \leq 1)}{N}$$

Donde $I(\cdot)$ es la función indicadora.

#### Paso 4: Ejemplo Numérico

| N (puntos) | M (dentro) | π estimado | Área Piscina (m²) | Costo ($) | % Error |
|---|---|---|---|---|---|
| 100 | 79 | 3.1600 | 79.00 | $3,950 | 0.58% |
| 1,000 | 786 | 3.1440 | 78.60 | $3,930 | 0.08% |
| 10,000 | 7,854 | 3.1416 | 78.54 | $3,927 | 0.01% |
| 100,000 | 78,540 | 3.14160 | 78.540 | $3,927.00 | 0.0003% |
| 1,000,000 | 785,398 | 3.141592 | 78.5398 | $3,926.99 | 0.00003% |

**Conclusión**: Con solo 10,000 puntos obtenemos una precisión de ±1 metro cuadrado en el cálculo del área.

#### Paso 5: Visualización

El proceso se visualiza así (puntos rojos = dentro, azules = fuera):

```
┌─────────────────────────────┐
│ ● ● ● ● ● ● ● ● ● ● ● ● ● │
│ ● ○ ○ ○ ○ ○ ○ ○ ○ ○ ● ● │
│ ● ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ ● │
│ ● ● ○ ○ ○ ○ ○ ○ ○ ● ● ● │
│ ● ● ○ ○ ○ ○ ○ ○ ● ● ● ● │
│ ● ● ○ ○ ○ ○ ○ ○ ● ● ● ● │
│ ● ● ○ ○ ○ ○ ○ ○ ● ● ● ● │
│ ● ● ● ○ ○ ○ ○ ● ● ● ● ● │
│ ● ● ● ● ● ● ● ● ● ● ● ● │
│ ● ● ● ● ● ● ● ● ● ● ● ● │
└─────────────────────────────┘

● = Puntos dentro del círculo (señal WiFi fuerte, pintura mojada)
○ = Puntos fuera del círculo (sin señal, pintura seca)
```

#### Paso 6: Código

```python
import random
import math

def estimar_area_circular(num_puntos, radio_circulo, lado_cuadrado):
    """
    Estima el área de un círculo usando Montecarlo.
    
    Aplicación práctica: calcular área de piscina, cobertura WiFi, etc.
    """
    dentro = 0
    
    # Normalizar a [0, 1]
    radio_normalizado = radio_circulo / lado_cuadrado
    
    for _ in range(num_puntos):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        distancia = math.sqrt(x**2 + y**2)
        
        if distancia <= radio_normalizado:
            dentro += 1
    
    # Calcular área
    area_cuadrado = lado_cuadrado ** 2
    area_circulo = area_cuadrado * (dentro / num_puntos)
    
    return area_circulo, (dentro / num_puntos) * 100

# Uso Real
print("=== APLICACIÓN PRÁCTICA: PISCINA CIRCULAR ===")
radio_piscina = 5  # metros
lado_sala = 10      # metros
area_estimada, cobertura = estimar_area_circular(100000, radio_piscina, lado_sala)
print(f"Área estimada de la piscina: {area_estimada:.2f} m²")
print(f"Área real: {math.pi * radio_piscina**2:.2f} m²")
print(f"Costo de pintura (a $50/m²): ${area_estimada * 50:.2f}")
```

---

## Análisis de Error y Convergencia

### Convergencia

La convergencia del método de Montecarlo sigue esta ecuación:

$$\text{Error} \propto \frac{1}{\sqrt{N}}$$

### Tabla de Convergencia

| Aumento de Puntos | Mejora en Precisión |
|---|---|
| 10x más puntos | √10 ≈ 3.16x mejor (Mejora de 1 decimal) |
| 100x más puntos | √100 = 10x mejor (Mejora de 2 decimales) |
| 1,000x más puntos | √1000 ≈ 31.6x mejor (Mejora de 1.5 decimales) |

### Intervalo de Confianza

El intervalo de confianza del 95% es:

$$IC = \hat{\theta} \pm 1.96 \times \frac{\sigma_{\hat{\theta}}}{\sqrt{N}}$$

Donde:
- $\hat{\theta}$ = estimación puntual
- $\sigma_{\hat{\theta}}$ = desviación estándar de la estimación
- $N$ = número de muestras

### Tasa de Convergencia

La velocidad de convergencia depende de:

$$\text{Velocidad} = \frac{\sigma}{\sqrt{N}}$$

**Análisis**:
- Aumentar $N$ es lineal (número de muestras)
- Reducir $\sigma$ requiere técnicas de variancia reducida
- El método converge lentamente comparado con métodos determinísticos

---

## Aplicaciones Prácticas

### 1. **Finanzas**

#### Valuación de Opciones

$$C = e^{-rT} \mathbb{E}[\max(S_T - K, 0)]$$

**Estimación por Montecarlo**:
```
1. Simular trayectorias de precios
2. Calcular payoff final
3. Promediar resultados descontados
```

**Ejemplo**: Opción call europea con Black-Scholes

### 2. **Física**

#### Cálculo de Integrales

$$\int_0^{\infty} e^{-x^2} dx \approx \frac{\sqrt{\pi}}{2}$$

#### Simulación de Sistemas Complejos

- Transporte de radiación
- Comportamiento de partículas
- Propagación de ondas

### 3. **Ingeniería**

#### Análisis de Confiabilidad

$$R(t) = \frac{\text{Simulaciones exitosas}}{\text{Total de simulaciones}}$$

#### Análisis de Sensibilidad

Identificar parámetros críticos mediante variación aleatoria.

### 4. **Machine Learning**

#### Muestreo de Distribuciones

- Gibbs Sampling
- Variational Inference
- Generative Models

### 5. **Biología Computacional**

#### Modelado Estocástico

- Dinámica de poblaciones
- Propagación de enfermedades
- Evolución molecular

---

## Ventajas y Desventajas

### Ventajas

| Ventaja | Descripción |
|---|---|
| **Simplicidad** | Fácil de implementar |
| **Escalabilidad** | Funciona en problemas de alta dimensión |
| **Flexibilidad** | Adaptable a diversos problemas |
| **Robustez** | Poco sensible a irregularidades |
| **Paralelización** | Fácil de paralelizar |
| **Independencia** | Cada muestra es independiente |

### Desventajas

| Desventaja | Descripción |
|---|---|
| **Lentitud** | Convergencia lenta (∝ 1/√N) |
| **Aleatoriedad** | Resultados varían entre ejecuciones |
| **Variancia** | Alta variancia para problemas complejos |
| **Memoria** | Requiere almacenar muchas muestras |
| **Mala convergencia en 1D** | Peor que métodos cuadratura en baja dimensión |
| **Generador de números** | Depende de la calidad del generador |

---

## Comparación con Otros Métodos

| Característica | Montecarlo | Cuadratura Numérica | Métodos Determinísticos |
|---|---|---|---|
| **Dimensiones** | Excelente (D>5) | Pobre | Excelente (D<5) |
| **Convergencia** | Lenta | Rápida | Muy rápida |
| **Tasa** | 1/√N | Exponencial | Exponencial |
| **Implementación** | Simple | Compleja | Moderada |
| **Problemas Irregulares** | Buena | Pobre | Pobre |

---

## Mejoras y Técnicas de Optimización

### 1. **Reducción de Variancia**

#### Antitéticas
$$\hat{I} = \frac{1}{2N} \sum_{i=1}^{N} [f(U_i) + f(1-U_i)]$$

**Mejora**: Reduce variancia hasta 50%

#### Control Variates
$$\hat{I} = \frac{1}{N} \sum_{i=1}^{N} [f(X_i) - c(g(X_i) - \mathbb{E}[g])]$$

**Mejora**: Eficiente si $g$ correlaciona con $f$

### 2. **Muestreo Estratificado**

Dividir dominio en estratos:

$$\hat{I} = \sum_{k=1}^{K} w_k \frac{1}{N_k} \sum_{i=1}^{N_k} f(X_{k,i})$$

**Mejora**: Reduce variancia significativamente

### 3. **Importancia Sampling**

$$\hat{I} = \frac{1}{N} \sum_{i=1}^{N} \frac{f(X_i)}{g(X_i)}$$

**Mejora**: Mejor eficiencia para funciones con picos

### 4. **Muestreo Secuencial Adaptativo**

Ajustar muestreo según resultados previos.

**Mejora**: Concentra muestreo donde más importa

---

## Casos de Uso del Mundo Real

### Caso 1: Estimación de Riesgos Financieros

**Empresa**: Goldman Sachs usa Montecarlo para VaR (Value at Risk)

```
Proceso:
1. Simular 10,000 escenarios de mercado
2. Calcular pérdidas/ganancias
3. Determinar percentil 99% como VaR
```

### Caso 2: Simulación Climática

**Institución**: NOAA utiliza Montecarlo en predicciones

```
Proceso:
1. Generar variaciones en condiciones iniciales
2. Ejecutar modelo de clima
3. Analizar distribución de resultados
```

### Caso 3: Control de Calidad

**Industria**: Manufactura electrónica

```
Proceso:
1. Simular variabilidad en producción
2. Calcular tasa de defectos
3. Optimizar procesos
```

### Caso 4: Análisis de Confiabilidad

**Sector**: Aviación

```
Proceso:
1. Simular fallos de componentes
2. Calcular probabilidad de sistema
3. Mejorar diseño
```

---

## Implementación en Diferentes Lenguajes

### Python
```python
import numpy as np
puntos = np.random.uniform(0, 1, (N, 2))
distancias = np.sqrt(puntos[:, 0]**2 + puntos[:, 1]**2)
dentro = (distancias <= 1).sum()
pi = 4 * dentro / N
```

### C++
```cpp
int dentro = 0;
for(int i = 0; i < N; i++) {
    double x = (double)rand() / RAND_MAX;
    double y = (double)rand() / RAND_MAX;
    if(x*x + y*y <= 1) dentro++;
}
double pi = 4.0 * dentro / N;
```

### R
```r
x <- runif(N, 0, 1)
y <- runif(N, 0, 1)
distancias <- sqrt(x^2 + y^2)
dentro <- sum(distancias <= 1)
pi <- 4 * dentro / N
```

---

## Conclusiones

### Puntos Clave

1. ✅ El Método de Montecarlo es versátil y poderoso
2. ✅ Especialmente útil en alta dimensionalidad
3. ✅ La convergencia mejora con √N
4. ✅ Se puede optimizar con técnicas de reducción de variancia
5. ✅ Ampliamente aplicado en ciencia, ingeniería y finanzas

### Cuándo Usarlo

**Usar Montecarlo cuando**:
- Problema de alta dimensionalidad
- Solución determinística es difícil
- Se puede generar muestras aleatorias
- Error estadístico es aceptable
- Se requiere flexibilidad

**No usar Montecarlo cuando**:
- Problema en 1-3 dimensiones (mejor usar cuadratura)
- Se necesita solución exacta
- Tiempo computacional es crítico
- Generador de números aleatorios es pobre

---

## Referencias y Lecturas Adicionales

- Metropolis, N. & Ulam, S. (1949). "The Monte Carlo Method"
- Press, W.H. et al. (2007). "Numerical Recipes"
- Caflisch, R.E. (1998). "Monte Carlo and quasi-Monte Carlo methods"

---

**Documento Actualizado**: 2024
**Nivel**: Intermedio
**Requisitos Previos**: Probabilidad, Estadística, Programación
