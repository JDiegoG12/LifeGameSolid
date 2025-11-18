# main.py

"""
Punto de Entrada Principal para la Simulación del Juego de la Vida.

Este script se encarga de:
1.  Definir una clase que hereda de Thread para encapsular la aplicación.
2.  Lanzar una instancia de esa clase, ejecutando así toda la lógica
    de la simulación en un hilo secundario.
"""

import sys
import threading

# --- Importación de los componentes de nuestra aplicación ---
from src.automaton.grid import Grid
from src.logic.boundary_conditions import CyclicBoundary
from src.logic.evolution_rules import ConwayRule
from src.rendering.pygame_renderer import PygameRenderer
from src.simulation.simulator import Simulator


class SimulationAppThread(threading.Thread):
    """
    Esta clase encapsula toda la aplicación en un hilo.
    Su única responsabilidad es ejecutar la función main().
    """
    def __init__(self):
        """Inicializa el hilo base."""
        threading.Thread.__init__(self)
        self.name = "GameOfLifeThread"

    def run(self):
        """
        El punto de entrada del hilo. Al iniciar, llama a main().
        """
        print(f"Iniciando la aplicación en el hilo '{self.name}'...")
        # Llama a la función que contiene toda la lógica de la aplicación.
        main()


def main():
    """
    Función principal que configura e inicia la simulación.
    Esta función ahora es ejecutada por el hilo 'SimulationAppThread'.
    """
    # --- 1. Validación de los Argumentos de la Línea de Comandos ---
    if len(sys.argv) != 3:
        print("Uso: python main.py <ancho_grid> <alto_grid>")
        sys.exit(1)

    try:
        grid_width = int(sys.argv[1])
        grid_height = int(sys.argv[2])
        if grid_width <= 0 or grid_height <= 0:
            raise ValueError("Las dimensiones deben ser números positivos.")
    except ValueError as e:
        print(f"Error: Argumentos inválidos. {e}")
        sys.exit(1)

    # --- 2. Creación de las Instancias (Composición de Objetos) ---
    print("Inicializando componentes de la simulación...")
    
    # Modelo del Autómata
    grid = Grid(grid_width, grid_height)
    grid.initialize_randomly()

    # Lógica de la Simulación
    boundary_condition = CyclicBoundary()
    evolution_rule = ConwayRule()

    # Visualización
    renderer = PygameRenderer(grid_width, grid_height)

    # Orquestador
    simulator = Simulator(grid, boundary_condition, evolution_rule, renderer)

    # --- 3. Lanzamiento de la Simulación ---
    # El hilo ejecutará la simulación hasta que se cierre la ventana.
    simulator.run()
    
    # Esta línea se ejecutará cuando la simulación termine.
    print(f"El hilo de la simulación '{threading.current_thread().name}' ha finalizado.")


# --- Bloque de Ejecución Principal ---
# Este es el verdadero punto de entrada del programa.
if __name__ == "__main__":
    # 1. Crear una instancia de nuestro hilo de aplicación.
    app_thread = SimulationAppThread()
    
    # 2. Iniciar el hilo. Esto ejecutará el método .run() en segundo plano.
    app_thread.start()
    
    # El hilo original (el principal) puede terminar aquí, mientras que
    # el hilo de la aplicación continúa ejecutándose.
    print("Hilo de arranque ha completado su tarea.")