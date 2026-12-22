"""Parametry algorytmu mrówkowego."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ACOParams:
    n_ants: int = 20        # liczba mrówek w kolonii
    n_iterations: int = 100 # liczba iteracji algorytmu
    alpha: float = 1.0      # waga feromonu w regule
    beta: float = 2.0       # waga heurystyki w regule
    rho: float = 0.1        # współczynnik parowania feromonu, 0 < rho <= 1
    initial_pheromone: float = 1.0 # początkowa ilość feromonu na przedmiotach

    def __post_init__(self) -> None:
        if self.n_ants <= 0:
            raise ValueError("n_ants musi być dodatnie")
        if self.n_iterations <= 0:
            raise ValueError("n_iterations musi być dodatnie")
        if self.alpha < 0 or self.beta < 0:
            raise ValueError("alpha i beta nie mogą być ujemne")
        if not 0 < self.rho <= 1:
            raise ValueError("rho musi być w przedziale (0, 1]")
        if self.initial_pheromone <= 0:
            raise ValueError("initial_pheromone musi być dodatnie")
        