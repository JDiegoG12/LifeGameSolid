# src/rendering/pygame_renderer.py

"""
Módulo de Renderizado con Pygame.

Este módulo contiene la clase `PygameRenderer`, que gestiona la visualización
utilizando la técnica de Doble Búfer para un rendimiento óptimo.
"""

import pygame
from src.automaton.grid import Grid
from src.config import CELL_DIMENSIONS, COLORS, WINDOW_TITLE, VERSION, FRAMERATE

class PygameRenderer:
    """
    Gestiona la renderización usando Pygame y una estrategia de Doble Búfer.

    Dibuja el estado del grid en una superficie de fondo invisible y luego
    vuelca esa superficie a la pantalla en una sola operación rápida (blit),
    evitando cuellos de botella de renderizado y asegurando la fluidez.
    """
    def __init__(self, grid_width: int, grid_height: int):
        pygame.init()

        window_width = grid_width * CELL_DIMENSIONS[0]
        window_height = grid_height * CELL_DIMENSIONS[1]
        
        self._screen = pygame.display.set_mode((window_width, window_height))
        pygame.display.set_caption(f"{WINDOW_TITLE} v{VERSION}")
        
        # --- CAMBIO CLAVE: Creación del búfer de fondo ---
        # Creamos una superficie con las mismas dimensiones que la pantalla.
        # .convert() optimiza su formato de píxeles para blitting rápido.
        self._background = self._screen.convert()

        self._clock = pygame.time.Clock()

    def draw(self, grid: Grid):
        """
        Dibuja el estado del grid usando la técnica de Doble Búfer.
        """
        background_color = COLORS.get(0, (0, 0, 0))
        alive_color = COLORS.get(1, (255, 255, 255))

        # --- CAMBIO CLAVE: Dibujamos sobre el búfer de fondo, no la pantalla ---
        self._background.fill(background_color)
        
        for x, y, cell in grid:
            if cell.is_alive():
                rect = pygame.Rect(
                    x * CELL_DIMENSIONS[0],
                    y * CELL_DIMENSIONS[1],
                    CELL_DIMENSIONS[0],
                    CELL_DIMENSIONS[1]
                )
                # Todas las operaciones de dibujo lentas se hacen aquí,
                # fuera de la pantalla visible.
                pygame.draw.rect(self._background, alive_color, rect)

        # --- CAMBIO CLAVE: Volcamos el fondo a la pantalla ---
        # Copiamos el búfer de fondo ya dibujado a la pantalla principal.
        # Esta es una única operación muy rápida.
        self._screen.blit(self._background, (0, 0))

    def handle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
        return False

    def update_display(self):
        """
        Actualiza la pantalla para mostrar los cambios dibujados.
        `flip()` muestra el resultado final del `blit` que hicimos en `draw`.
        """
        pygame.display.flip()

    def tick(self):
        self._clock.tick(FRAMERATE)

    @staticmethod
    def quit():
        pygame.quit()