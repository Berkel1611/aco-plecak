"""Operacje na feromonie τ: start, parowanie i depozyt (feromon leży na przedmiotach)."""

from collections.abc import Sequence

from aco_plecak.core import KnapsackInstance
from aco_plecak.problem.evaluation import total_value


def init_pheromone(n_items: int, initial: float) -> list[float]:
    """Na start każdy przedmiot ma tyle samo feromonu."""
    return [initial] * n_items


def evaporate(pheromone: Sequence[float], rho: float) -> list[float]:
    """Parowanie: τ_i ← (1 − ρ) · τ_i."""
    return [(1 - rho) * t for t in pheromone]


def deposit(
        pheromone: Sequence[float],
        instance: KnapsackInstance,
        solutions: Sequence[Sequence[int]],
) -> list[float]:
    """Każda mrówka dokłada feromon na przedmioty ze swojego plecaka.

    Porcja = wartość plecaka / wartość wszystkich przedmiotów, czyli liczba od 0 do 1:
    im lepszy plecak, tym więcej feromonu.
    """
    updated = list(pheromone)
    all_value = sum(instance.values)
    if all_value <= 0:
        return updated

    for items in solutions:
        amount = total_value(instance, items) / all_value
        for i in items:
            updated[i] += amount
    return updated
