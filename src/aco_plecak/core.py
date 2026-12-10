"""Wspólne struktury danych projektu: instancja problemu i wynik solvera."""

from dataclasses import dataclass


@dataclass(frozen=True)
class KnapsackInstance:
    """Instancja dyskretnego problemu plecakowego 0/1."""

    name: str
    values: tuple[int, ...]
    weights: tuple[int, ...]
    capacity: int
    optimum: int | None = None

    def __post_init__(self) -> None:
        # Zamiana list na krotki, żeby instancja była naprawdę niezmienna.
        object.__setattr__(self, "values", tuple(self.values))
        object.__setattr__(self, "weights", tuple(self.weights))

        if len(self.values) != len(self.weights):
            raise ValueError("values i weights muszą mieć tę samą długość")
        if any(w <= 0 for w in self.weights):
            raise ValueError("wszystkie wagi muszą być dodatnie")
        if self.capacity < 0:
            raise ValueError("pojemność nie może być ujemna")

    @property
    def n_items(self) -> int:
        """Liczba przedmiotów."""
        return len(self.values)


@dataclass(frozen=True)
class IterationStats:
    """Statystyki jednej iteracji algorytmu."""

    best_so_far: int    # najlepsza wartość znaleziona do tej iteracji włącznie
    colony_mean: float  # średnia wartość plecaków mrówek w tej iteracji
    colony_min: int     # najgorszy plecak w tej iteracji
    colony_max: int     # najlepszy plecak w tej iteracji


@dataclass(frozen=True)
class SolverResult:
    """Wynik jednego uruchomienia solvera."""

    best_value: int
    best_items: tuple[int, ...]  # indeksy wybranych przedmiotów
    history: tuple[IterationStats, ...]  # statystyki kolejnych iteracji
