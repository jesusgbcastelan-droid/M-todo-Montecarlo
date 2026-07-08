"""
Ejemplos Prácticos del Método de Montecarlo
============================================
Este programa demuestra el método de Montecarlo con problemas reales del día a día:

1. PISCINA CIRCULAR: Calcular el área para saber cuánta pintura necesitas
2. COBERTURA WiFi: Determinar qué porcentaje de tu sala cubre el router
3. ESTIMACIÓN DE PI: Referencia matemática clásica
"""

import random
import math
import matplotlib.pyplot as plt


# ============================================================================
# PROBLEMA 1: ÁREA DE UNA PISCINA CIRCULAR
# ============================================================================

def calcular_area_piscina(num_puntos, radio_piscina_m, lado_sala_m):
    """
    APLICACIÓN PRÁCTICA: Calcular el área de una piscina circular.
    
    Escenario Real:
    - Tienes una piscina circular de radio desconocido en tu patio
    - Necesitas calcular su área para comprar pintura impermeabilizante
    - La pintura cuesta $50 por metro cuadrado
    
    Solución Montecarlo:
    1. Lanza "personas" aleatoriamente en el patio (imagina paracaídas)
    2. Cuenta cuántas caen EN la piscina (se mojan)
    3. Calcula: Área = (Mojadas / Total) × Área del patio
    
    Args:
        num_puntos: Número de "lanzamientos"
        radio_piscina_m: Radio real de la piscina en metros
        lado_sala_m: Lado del patio cuadrado en metros
        
    Returns:
        tuple: (área_estimada, porcentaje_mojado, costo_pintura)
    """
    dentro = 0
    radius_normalizado = radio_piscina_m / lado_sala_m
    
    for _ in range(num_puntos):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        distancia = math.sqrt(x**2 + y**2)
        if distancia <= radius_normalizado:
            dentro += 1
    
    area_patio = lado_sala_m ** 2
    area_estimada = area_patio * (dentro / num_puntos)
    porcentaje = (dentro / num_puntos) * 100
    costo_pintura = area_estimada * 50  # $50 por metro cuadrado
    
    return area_estimada, porcentaje, costo_pintura


# ============================================================================
# PROBLEMA 2: COBERTURA DE WiFi EN UNA SALA
# ============================================================================

def calcular_cobertura_wifi(num_puntos, rango_wifi_m, radio_sala_m):
    """
    APLICACIÓN PRÁCTICA: Calcular cobertura WiFi en una sala circular.
    
    Escenario Real:
    - Tienes un router en la esquina de una sala
    - El router tiene rango de cobertura de 10 metros
    - Necesitas saber qué porcentaje de la sala tiene buena señal
    
    Solución Montecarlo:
    1. Simula 100,000 posiciones aleatorias dentro de la sala
    2. Para cada posición, calcula distancia al router
    3. Cuenta cuántas están dentro del rango de cobertura
    4. Porcentaje = (Con cobertura / Total) × 100%
    
    Args:
        num_puntos: Número de posiciones simuladas
        rango_wifi_m: Rango del router en metros
        radio_sala_m: Radio de la sala circular en metros
        
    Returns:
        tuple: (porcentaje_cobertura, num_con_cobertura)
    """
    con_cobertura = 0
    radio_normalizado = rango_wifi_m / radio_sala_m
    
    for _ in range(num_puntos):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        
        # Verificar si el punto está dentro de la sala circular
        if x**2 + y**2 <= 1:
            # Calcular distancia al router (en la esquina)
            distancia_router = math.sqrt(x**2 + y**2)
            if distancia_router <= radio_normalizado:
                con_cobertura += 1
    
    porcentaje = (con_cobertura / num_puntos) * 100
    return porcentaje, con_cobertura


# ============================================================================
# PROBLEMA 3: ESTIMACIÓN DE PI (REFERENCIA MATEMÁTICA)
# ============================================================================

def estimar_pi(num_puntos):
    """
    Estima el valor de Pi usando el método de Montecarlo.
    Este es el ejemplo clásico que se enseña en matemáticas.
    
    La misma lógica se aplica a problemas reales como piscinas y WiFi.
    """
    dentro = 0
    
    for _ in range(num_puntos):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        
        distancia = math.sqrt(x**2 + y**2)
        if distancia <= 1:
            dentro += 1
    
    pi_estimado = 4 * dentro / num_puntos
    return pi_estimado, dentro


# ============================================================================
# VISUALIZACIÓN
# ============================================================================

def visualizar_piscina(num_puntos, radio_piscina):
    """Visualiza el problema de la piscina."""
    dentro = []
    fuera = []
    
    radio_norm = radio_piscina / 10
    
    for _ in range(num_puntos):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        
        if math.sqrt(x**2 + y**2) <= radio_norm:
            dentro.append((x, y))
        else:
            fuera.append((x, y))
    
    fig, ax = plt.subplots(figsize=(10, 10))
    
    if dentro:
        x_in, y_in = zip(*dentro)
        ax.scatter(x_in, y_in, color='cyan', s=2, alpha=0.6, label='Dentro de la piscina (mojado)')
    
    if fuera:
        x_out, y_out = zip(*fuera)
        ax.scatter(x_out, y_out, color='brown', s=2, alpha=0.6, label='Fuera de la piscina (seco)')
    
    # Dibujar círculo
    theta = [i * 0.01 for i in range(628)]
    circulo_x = [radio_norm * math.cos(t) for t in theta]
    circulo_y = [radio_norm * math.sin(t) for t in theta]
    ax.plot(circulo_x, circulo_y, 'blue', linewidth=3, label='Borde de piscina')
    
    # Rectángulo del patio
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, fill=False, edgecolor='black', linewidth=2))
    
    area_real = math.pi * (radio_piscina ** 2)
    ax.set_xlim(-0.1, 1.1)
    ax.set_ylim(-0.1, 1.1)
    ax.set_aspect('equal')
    ax.set_xlabel('Distancia (normalizada)')
    ax.set_ylabel('Distancia (normalizada)')
    ax.set_title(f'Piscina Circular - Cálculo de Área\nÁrea Real: {area_real:.2f} m²')
    ax.legend(loc='upper right')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('C:\\Users\\albin\\Desktop\\Metodo de Montecarlo\\01_piscina.png', dpi=150)
    print("✓ Imagen guardada: 01_piscina.png")
    plt.close()


def visualizar_wifi(num_puntos, rango_wifi):
    """Visualiza el problema de cobertura WiFi."""
    en_rango = []
    fuera_rango = []
    fuera_sala = []
    
    rango_norm = rango_wifi / 10
    
    for _ in range(num_puntos):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        
        en_sala = (x**2 + y**2) <= 1
        distancia = math.sqrt(x**2 + y**2)
        
        if en_sala:
            if distancia <= rango_norm:
                en_rango.append((x, y))
            else:
                fuera_rango.append((x, y))
        else:
            fuera_sala.append((x, y))
    
    fig, ax = plt.subplots(figsize=(10, 10))
    
    if en_rango:
        x_in, y_in = zip(*en_rango)
        ax.scatter(x_in, y_in, color='green', s=3, alpha=0.7, label='Buena señal WiFi')
    
    if fuera_rango:
        x_out, y_out = zip(*fuera_rango)
        ax.scatter(x_out, y_out, color='red', s=3, alpha=0.7, label='Mala/sin señal WiFi')
    
    if fuera_sala:
        x_out2, y_out2 = zip(*fuera_sala)
        ax.scatter(x_out2, y_out2, color='gray', s=2, alpha=0.3, label='Fuera de la sala')
    
    # Sala circular
    theta = [i * 0.01 for i in range(628)]
    sala_x = [math.cos(t) for t in theta]
    sala_y = [math.sin(t) for t in theta]
    ax.plot(sala_x, sala_y, 'black', linewidth=3, label='Límite de sala')
    
    # Rango WiFi (círculo)
    wifi_x = [rango_norm * math.cos(t) for t in theta]
    wifi_y = [rango_norm * math.sin(t) for t in theta]
    ax.plot(wifi_x, wifi_y, 'green', linewidth=2, linestyle='--', label='Rango del router')
    
    # Router en esquina
    ax.plot([-1], [-1], 'b*', markersize=20, label='Router')
    
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect('equal')
    ax.set_xlabel('X (metros)')
    ax.set_ylabel('Y (metros)')
    ax.set_title(f'Cobertura WiFi en Sala\nRango Router: {rango_wifi}m')
    ax.legend(loc='upper right')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('C:\\Users\\albin\\Desktop\\Metodo de Montecarlo\\02_wifi.png', dpi=150)
    print("✓ Imagen guardada: 02_wifi.png")
    plt.close()


def graficar_convergencia():
    """Muestra cómo mejora la precisión con más puntos."""
    numeros_puntos = [100, 500, 1000, 5000, 10000, 50000, 100000]
    estimaciones_pi = []
    errores = []
    
    for n in numeros_puntos:
        pi_est, _ = estimar_pi(n)
        estimaciones_pi.append(pi_est)
        error = abs(pi_est - math.pi)
        errores.append(error)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Gráfico 1: Convergencia de Pi
    ax1.semilogx(numeros_puntos, estimaciones_pi, 'b-o', linewidth=2, markersize=8, label='Pi Estimado')
    ax1.axhline(y=math.pi, color='r', linestyle='--', linewidth=2, label='Pi Real (3.14159...)')
    ax1.fill_between(numeros_puntos, math.pi - 0.01, math.pi + 0.01, alpha=0.2, color='green', label='Margen ±0.01')
    ax1.set_xlabel('Número de Puntos', fontsize=12)
    ax1.set_ylabel('Valor de Pi', fontsize=12)
    ax1.set_title('Convergencia: Cómo Montecarlo se Aproxima a Pi', fontsize=13, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Gráfico 2: Error vs Número de Puntos
    ax2.loglog(numeros_puntos, errores, 'g-s', linewidth=2, markersize=8, label='Error Real')
    # Línea de referencia 1/sqrt(N)
    referencia = [1 / math.sqrt(n) * 0.5 for n in numeros_puntos]
    ax2.loglog(numeros_puntos, referencia, 'r--', linewidth=2, label='Referencia: 1/√N')
    ax2.set_xlabel('Número de Puntos', fontsize=12)
    ax2.set_ylabel('Error Absoluto', fontsize=12)
    ax2.set_title('Disminución del Error (más puntos = mejor precisión)', fontsize=13, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3, which='both')
    
    plt.tight_layout()
    plt.savefig('C:\\Users\\albin\\Desktop\\Metodo de Montecarlo\\03_convergencia.png', dpi=150)
    print("✓ Imagen guardada: 03_convergencia.png")
    plt.close()


# ============================================================================
# MAIN: DEMOSTRACIÓN COMPLETA
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*80)
    print(" MÉTODO DE MONTECARLO: EJEMPLOS PRÁCTICOS DEL MUNDO REAL")
    print("="*80)
    
    # PROBLEMA 1: PISCINA
    print("\n" + "-"*80)
    print("PROBLEMA 1: CALCULAR ÁREA DE UNA PISCINA CIRCULAR")
    print("-"*80)
    print("""
    Escenario: Tienes una piscina circular en tu patio cuadrado de 10m × 10m.
    El radio de la piscina es de 5 metros.
    Necesitas pintura impermeabilizante que cuesta $50 por metro cuadrado.
    """)
    
    num_puntos = 100000
    radio_piscina = 5
    lado_patio = 10
    
    area_est, porcentaje, costo = calcular_area_piscina(num_puntos, radio_piscina, lado_patio)
    area_real = math.pi * (radio_piscina ** 2)
    
    print(f"  Simulación con {num_puntos:,} puntos aleatorios:")
    print(f"  ✓ Área estimada:    {area_est:.2f} m²")
    print(f"  ✓ Área real (π×r²): {area_real:.2f} m²")
    print(f"  ✓ Error:            {abs(area_est - area_real):.2f} m²")
    print(f"  ✓ Porcentaje mojado: {porcentaje:.2f}%")
    print(f"  ✓ Costo de pintura:  ${costo:.2f}")
    
    # PROBLEMA 2: WiFi
    print("\n" + "-"*80)
    print("PROBLEMA 2: CALCULAR COBERTURA DE WiFi EN UNA SALA")
    print("-"*80)
    print("""
    Escenario: Tu sala es aproximadamente circular con radio de 8 metros.
    El router WiFi está en una esquina y tiene rango de 7 metros.
    ¿Qué porcentaje de la sala tiene buena señal?
    """)
    
    rango_wifi = 7
    radio_sala = 8
    
    porcentaje_wifi, puntos_cobertura = calcular_cobertura_wifi(100000, rango_wifi, radio_sala)
    
    print(f"  Simulación con 100,000 posiciones aleatorias:")
    print(f"  ✓ Cobertura WiFi:      {porcentaje_wifi:.2f}%")
    print(f"  ✓ Posiciones sin señal: {100 - porcentaje_wifi:.2f}%")
    print(f"  ✓ Conclusión: Necesitas un segundo router para mejorar la cobertura")
    
    # PROBLEMA 3: Pi (referencia)
    print("\n" + "-"*80)
    print("PROBLEMA 3: ESTIMACIÓN DE PI (REFERENCIA MATEMÁTICA)")
    print("-"*80)
    print("""
    Este es el ejemplo clásico. La misma lógica se aplica a piscinas y WiFi.
    """)
    
    pi_est, dentro = estimar_pi(100000)
    
    print(f"  Simulación con 100,000 puntos:")
    print(f"  ✓ Pi estimado:  {pi_est:.8f}")
    print(f"  ✓ Pi real:      {math.pi:.8f}")
    print(f"  ✓ Error:        {abs(pi_est - math.pi):.8f}")
    
    # Generar visualizaciones
    print("\n" + "-"*80)
    print("GENERANDO VISUALIZACIONES...")
    print("-"*80)
    
    visualizar_piscina(50000, radio_piscina)
    visualizar_wifi(50000, rango_wifi)
    graficar_convergencia()
    
    print("\n" + "="*80)
    print("✓ ¡ANÁLISIS COMPLETADO!")
    print("  Se han generado 3 gráficos:")
    print("  1. 01_piscina.png - Visualización del problema de la piscina")
    print("  2. 02_wifi.png - Visualización de cobertura WiFi")
    print("  3. 03_convergencia.png - Cómo mejora la precisión")
    print("="*80 + "\n")

