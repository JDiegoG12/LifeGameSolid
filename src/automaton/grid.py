# src/automaton/grid.py

"""
Módulo del Grid (Tablero).

Define la clase `Grid`, que actúa como un contenedor para todas las células
del autómata, organizándolas en una estructura bidimensional.
"""

import random
from .cell import Cell, CellState
from src.config import INITIAL_OCCUPANCY

class Grid:
    """
    Representa el tablero o espacio bidimensional del autómata celular.

    Su responsabilidad es crear y almacenar la colección de células,
    proporcionando acceso a ellas a través de sus coordenadas. No implementa
    ninguna lógica de simulación.
    """
    def __init__(self, width: int, height: int):
        """
        Inicializa el grid con unas dimensiones específicas.

        Args:
            width (int): El ancho del grid (número de columnas).
            height (int): La altura del grid (número de filas).
        """
        self.width = width
        self.height = height
        self._cells = [
            [Cell() for _ in range(width)] for _ in range(height)
        ]

    def initialize_randomly(self):
        """
        Inicializa el estado de cada célula en el grid de forma aleatoria.

        La probabilidad de que una célula comience viva está determinada
        por la constante `INITIAL_OCCUPANCY` del archivo de configuración.
        """
        for row in self._cells:
            for cell in row:
                if random.random() < INITIAL_OCCUPANCY:
                    cell.revive()
                else:
                    cell.kill()

    def get_cell(self, x: int, y: int) -> Cell:
        """
        Obtiene la célula en una coordenada específica.

        Args:
            x (int): La coordenada X (columna).
            y (int): La coordenada Y (fila).

        Returns:
            Cell: El objeto Cell en la posición (x, y).
        """
        return self._cells[y][x]

    def get_dimensions(self) -> tuple[int, int]:
        """
        Devuelve las dimensiones del grid.

        Returns:
            tuple[int, int]: Una tupla con el ancho y la altura del grid.
        """
        return (self.width, self.height)

    def __iter__(self):
        """
        Permite iterar sobre el grid, devolviendo coordenadas y célula.

        Yields:
            tuple[int, int, Cell]: Una tupla conteniendo la coordenada x,
                                   la coordenada y, y el objeto Cell.
        """
        for y in range(self.height):
            for x in range(self.width):
                yield x, y, self._cells[y][x]