"""Generator losowych instancji problemu plecakowego."""

import random
from typing import Literal

from aco_plecak.core import KnapsackInstance

InstanceKind = Literal["uncorrelated", "strongly_correlated"]


def generate_instance(
    n_items: int,
    kind: InstanceKind,
    seed: int,
    max_weight: int = 1000,
    capacity_ratio: float = 0.5,
) -> KnapsackInstance:
    """Tworzy losową instancję; to samo ziarno daje zawsze tę samą instancję."""
    if n_items <= 0:
        raise ValueError("n_items musi być dodatnie")
    if not 0 < capacity_ratio <= 1:
        raise ValueError("capacity_ratio musi być w przedziale (0, 1]")

    # własny generator z ziarna, nie globalny random
    rng = random.Random(seed)
    weights = [rng.randint(1, max_weight) for _ in range(n_items)]

    if kind == "uncorrelated":
        values = [rng.randint(1, max_weight) for _ in range(n_items)]
    elif kind == "strongly_correlated":
        values = [w + max_weight // 10 for w in weights]
    else:
        raise ValueError(f"nieznany typ instancji: {kind}")

    capacity = int(capacity_ratio * sum(weights))

    return KnapsackInstance(
        name=f"{kind}-n{n_items}-s{seed}",
        values=values,
        weights=weights,
        capacity=capacity,
    )
