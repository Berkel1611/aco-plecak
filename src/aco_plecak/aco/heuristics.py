"""Heurystyka η: atrakcyjność przedmiotów niezależna od feromonu."""

from aco_plecak.core import KnapsackInstance


def value_per_weight(instance: KnapsackInstance) -> tuple[float, ...]:
    """η_i = p_i / w_i, czyli wartość na jednostkę wagi każdego przedmiotu."""
    return tuple(v / w for v, w in zip(instance.values, instance.weights))
