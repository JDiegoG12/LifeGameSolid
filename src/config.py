# src/config.py

"""
Módulo de Configuración Global.

Este archivo contiene todas las constantes y parámetros de configuración
para la simulación del Juego de la Vida, como dimensiones, colores y tasas.
Su única responsabilidad es centralizar estos valores para facilitar
modificaciones y mantener el resto del código limpio de "números mágicos".
"""

# --- Título de la Ventana ---
WINDOW_TITLE = "Conway's Game of Life (SOLID)"
VERSION = "2.0"

# --- Configuración de la Simulación ---
# El número de frames por segundo a los que se actualizará la simulación.
FRAMERATE = 20

# La fracción del tablero que estará ocupada por células vivas al inicio.
# Un valor de 0.2 significa que aproximadamente el 20% de las células
# comenzarán vivas de forma aleatoria.
INITIAL_OCCUPANCY = 0.2

# --- Configuración de la Visualización ---
# Las dimensiones de cada célula en píxeles (ancho, alto).
CELL_DIMENSIONS = (8, 8)

# El diccionario de colores usado para la renderización.
# Las claves representan el estado de la célula (0 para muerta, 1 para viva).
# Los valores son tuplas RGB (Red, Green, Blue).
COLORS = {
    0: (20, 20, 20),    # Color para las células muertas (fondo oscuro)
    1: (0, 255, 127)    # Color para las células vivas (verde primavera)
}