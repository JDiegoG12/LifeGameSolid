# src/automaton/cell.py

"""
Módulo de la Célula.

Define la clase `Cell` y los posibles estados que puede tener.
La célula es la unidad fundamental del autómata celular.
"""

from enum import Enum

class CellState(Enum):
    """Enumeración para representar los estados posibles de una célula."""
    DEAD = 0
    ALIVE = 1

class Cell:
    """
    Representa una única célula en el autómata.

    Su única responsabilidad es mantener su estado actual (viva o muerta)
    y proporcionar métodos para consultar o modificar dicho estado.
    """
    def __init__(self, state: CellState = CellState.DEAD):
        """
        Inicializa la célula con un estado.

        Args:
            state (CellState): El estado inicial de la célula.
                               Por defecto, es DEAD.
        """
        self.state = state

    def is_alive(self) -> bool:
        """
        Verifica si la célula está viva.

        Returns:
            bool: True si la célula está viva, False en caso contrario.
        """
        return self.state == CellState.ALIVE

    def set_state(self, new_state: CellState):
        """
        Establece un nuevo estado para la célula.

        Args:
            new_state (CellState): El nuevo estado a asignar.
        """
        self.state = new_state

    def kill(self):
        """Establece el estado de la célula a DEAD."""
        self.set_state(CellState.DEAD)

    def revive(self):
        """Establece el estado de la célula a ALIVE."""
        self.set_state(CellState.ALIVE)