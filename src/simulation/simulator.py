# src/simulation/simulator.py

"""
Módulo del Simulador.

Contiene la clase `Simulator`, que actúa como el orquestador central de la
aplicación. Une todos los componentes (grid, reglas, renderizador) y
gestiona el bucle principal de la simulación.
"""

from src.automaton.grid import Grid
from src.logic.boundary_conditions import BoundaryCondition
from src.logic.evolution_rules import EvolutionRule
from src.rendering.pygame_renderer import PygameRenderer

class Simulator:
    """
    Orquesta la simulación del Juego de la Vida.

    Esta clase utiliza la inyección de dependencias para recibir los
    componentes necesarios. Su responsabilidad es gestionar el flujo
    de la simulación: ejecutar el bucle principal, calcular el siguiente
    estado del grid y coordinar la renderización.
    """
    def __init__(
        self,
        grid: Grid,
        boundary_condition: BoundaryCondition,
        rule: EvolutionRule,
        renderer: PygameRenderer
    ):
        self._grid = grid
        self._boundary_condition = boundary_condition
        self._rule = rule
        self._renderer = renderer

    def run(self):
        """
        Inicia y ejecuta el bucle principal de la simulación.

        El bucle sigue una estructura robusta para asegurar la responsividad
        de la aplicación, incluso cuando no está en primer plano.
        """
        running = True
        while running:
            # 1. Pausar para mantener el framerate y ceder control al SO.
            # Esta es la clave para evitar el congelamiento. Al hacerlo al
            # principio, garantizamos un ritmo constante y predecible.
            self._renderer.tick()

            # 2. Manejar eventos del usuario (ej. cerrar la ventana).
            # Es importante hacerlo después de la pausa para que la cola
            # de eventos esté actualizada.
            if self._renderer.handle_events():
                running = False

            # 3. Calcular el siguiente estado del grid.
            self._compute_next_generation()

            # 4. Dibujar el estado actual y actualizar la pantalla.
            self._renderer.draw(self._grid)
            self._renderer.update_display()
        
        # Al salir del bucle, limpiar los recursos de Pygame.
        self._renderer.quit()
        print("Simulación terminada. ¡Gracias por jugar!")

    def _compute_next_generation(self):
        """
        Calcula el estado de cada célula para la siguiente generación de forma optimizada.
        """
        next_states = []
        for y in range(self._grid.height):
            row_states = []
            for x in range(self._grid.width):
                live_neighbors = self._boundary_condition.count_live_neighbors(self._grid, x, y)
                cell = self._grid.get_cell(x, y)
                next_state = self._rule.get_next_state(cell, live_neighbors)
                row_states.append(next_state)
            next_states.append(row_states)

        for y in range(self._grid.height):
            for x in range(self._grid.width):
                self._grid.get_cell(x, y).set_state(next_states[y][x])