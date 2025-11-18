# src/logic/boundary_conditions.py

"""
Módulo de Condiciones de Frontera.

Define cómo se manejan los bordes del grid al determinar los vecinos de una
célula. Esta versión está optimizada para devolver directamente el recuento
de vecinos vivos en lugar de una lista de objetos.
"""

from abc import ABC, abstractmethod
from src.automaton.grid import Grid

class BoundaryCondition(ABC):
    """
    Clase base abstracta para definir una condición de frontera.

    Establece un "contrato" optimizado para calcular directamente el número
    de vecinos vivos de una célula.
    """
    @abstractmethod
    def count_live_neighbors(self, grid: Grid, x: int, y: int) -> int:
        """
        Calcula el número de vecinos vivos para una célula en la posición (x, y).

        Args:
            grid (Grid): El grid que contiene a la célula.
            x (int): La coordenada X de la célula.
            y (int): La coordenada Y de la célula.

        Returns:
            int: El número de vecinos que están vivos.
        """
        pass

class CyclicBoundary(BoundaryCondition):
    """
    Implementa la condición de frontera.

    En esta implementación, el grid se "envuelve" sobre sí mismo. Esta versión
    está optimizada para contar directamente los vecinos vivos sin crear
    estructuras de datos intermedias.
    """
    def count_live_neighbors(self, grid: Grid, x: int, y: int) -> int:
        """
        Calcula los vecinos vivos usando la aritmética modular.

        Args:
            grid (Grid): El grid que contiene a la célula.
            x (int): La coordenada X de la célula.
            y (int): La coordenada Y de la célula.

        Returns:
            int: El número de los 8 vecinos de la célula que están vivos.
        """
        live_neighbors = 0
        width, height = grid.get_dimensions()

        # Se itera sobre un área de 3x3 alrededor de la célula (x, y)
        for i in range(-1, 2):
            for j in range(-1, 2):
                # Se omite la propia célula central
                if i == 0 and j == 0:
                    continue

                # Se calculan las coordenadas del vecino usando el operador módulo (%)
                neighbor_x = (x + i) % width
                neighbor_y = (y + j) % height

                # Se accede directamente a la célula vecina y se comprueba su estado.
                # Si está viva, se incrementa el contador.
                if grid.get_cell(neighbor_x, neighbor_y).is_alive():
                    live_neighbors += 1
        
        return live_neighbors