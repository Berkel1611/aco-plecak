"""Budowa rozwiązania przez jedną mrówkę."""

import random
from collections.abc import Sequence

from aco_plecak.core import KnapsackInstance


def attractiveness(
        pheromone: Sequence[float],
        heuristic: Sequence[float],
        alpha: float,
        beta: float
) -> tuple[float, ...]:
    """Atrakcyjność każdego przedmiotu."""
    return tuple(t**alpha * h**beta for t, h in zip(pheromone, heuristic))


def construct_solution(
        instance: KnapsackInstance,
        scores: Sequence[float],
        rng: random.Random,
) -> tuple[int, ...]:
    """Mrówka buduje plecak, losując przedmioty ruletką z wagami `scores`.

    W każdym kroku losuje jeden przedmiot spośród tych, które nie są jeszcze w plecaku
    i mieszczą się w pozostałej pojemności. Kończy, gdy nic się nie mieści.
    """
    remaining = instance.capacity
    taken = [False] * instance.n_items
    chosen = []

    while True:
        candidates = [
            i
            for i in range(instance.n_items)
            if not taken[i] and instance.weights[i] <= remaining
        ]
        if not candidates:
            break

        weights = [scores[i] for i in candidates]
        if sum(weights) > 0:
            item = rng.choices(candidates, weights=weights)[0]
        else:
            # wszystkie atrakcyjności zerowe - losujemy równomiernie
            item = rng.choice(candidates)

        chosen.append(item)
        taken[item] = True
        remaining -= instance.weights[item]

    return tuple(chosen)
