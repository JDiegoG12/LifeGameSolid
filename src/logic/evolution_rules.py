# src/logic/evolution_rules.py

"""
Módulo de Reglas de Evolución.

Define la lógica que determina el estado de una célula en la siguiente
generación. Esta versión está optimizada para trabajar con el recuento
directo de vecinos vivos.
"""

from abc import ABC, abstractmethod
from src.automaton.cell import Cell, CellState

class EvolutionRule(ABC):
    """
    Clase base abstracta para definir una regla de evolución.

    Establece el "contrato" para que las reglas calculen el siguiente
    estado de una célula basándose en el número de vecinos vivos.
    """
    @abstractmethod
    def get_next_state(self, cell: Cell, live_neighbors_count: int) -> CellState:
        """
        Calcula el estado que tendrá una célula en la siguiente generación.

        Args:
            cell (Cell): La célula cuyo estado futuro se va a calcular.
            live_neighbors_count (int): El número de sus vecinos que están vivos.

        Returns:
            CellState: El nuevo estado (ALIVE o DEAD) para la célula.
        """
        pass

class ConwayRule(EvolutionRule):
    """
    Implementa las reglas estándar del Juego de la Vida de John Conway.

    Las reglas, también conocidas como B3/S23, son:
    1.  Nacimiento (Birth): Una célula muerta con exactamente 3 vecinos vivos
        nace (se vuelve viva).
    2.  Supervivencia (Survival): Una célula viva con 2 o 3 vecinos vivos
        sobrevive a la siguiente generación.
    3.  Muerte (Death): Una célula viva muere por soledad o por sobrepoblación.
    """
    def get_next_state(self, cell: Cell, live_neighbors_count: int) -> CellState:
        """
        Aplica las reglas B3/S23 para determinar el siguiente estado.

        Args:
            cell (Cell): La célula actual.
            live_neighbors_count (int): El número de sus vecinos vivos.

        Returns:
            CellState: El estado resultante para la próxima generación.
        """
        if cell.is_alive():
            # Regla de Supervivencia: sobrevive con 2 o 3 vecinos vivos.
            if live_neighbors_count in [2, 3]:
                return CellState.ALIVE
            else:
                # Muere por soledad o sobrepoblación.
                return CellState.DEAD
        else:
            # Regla de Nacimiento: nace con exactamente 3 vecinos vivos.
            if live_neighbors_count == 3:
                return CellState.ALIVE
            else:
                # Permanece muerta.
                return CellState.DEAD