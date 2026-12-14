"""Ocena rozwiązań problemu plecakowego: wartość, waga i dopuszczalność."""

from collections.abc import Sequence

from aco_plecak.core import KnapsackInstance


def total_value(instance: KnapsackInstance, items: Sequence[int]) -> int:
    """Suma wartości wybranych przedmiotów."""
    return sum(instance.values[i] for i in items)


def total_weight(instance: KnapsackInstance, items: Sequence[int]) -> int:
    """Suma wag wybranych przedmiotów."""
    return sum(instance.weights[i] for i in items)


def is_feasible(instance: KnapsackInstance, items: Sequence[int]) -> bool:
    """Czy wybrane rozwiązanie jest poprawne."""
    if any(i < 0 or i >= instance.n_items for i in items):
        return False  # indeksy przedmiotów poza zakresem
    if len(set(items)) != len(items):
        return False  # powtarzające się przedmioty
    # waga nie przekracza pojemności
    return total_weight(instance, items) <= instance.capacity
