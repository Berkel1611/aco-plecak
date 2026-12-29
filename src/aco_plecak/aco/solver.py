"""Główna pętla algorytmu mrówkowego (wariant Ant System)."""

import random
from statistics import mean

from aco_plecak.aco.construction import attractiveness, construct_solution
from aco_plecak.aco.heuristics import value_per_weight
from aco_plecak.aco.params import ACOParams
from aco_plecak.aco.pheromone import deposit, evaporate, init_pheromone
from aco_plecak.core import IterationStats, KnapsackInstance, SolverResult
from aco_plecak.problem.evaluation import total_value


def solve(instance: KnapsackInstance, params: ACOParams, seed: int) -> SolverResult:
    """Szuka najlepszego plecaka; to samo ziarno daje zawsze ten sam wynik."""
    rng = random.Random(seed)
    heuristic = value_per_weight(instance)
    pheromone = init_pheromone(instance.n_items, params.initial_pheromone)

    best_value = 0
    best_items: tuple[int, ...] = ()
    history = []

    for _ in range(params.n_iterations):
        # 1. każda mrówka buduje swój plecak
        scores = attractiveness(pheromone, heuristic, params.alpha, params.beta)
        solutions = [
            construct_solution(instance, scores, rng) for _ in range(params.n_ants)
        ]
        values = [total_value(instance, items) for items in solutions]

        # 2. zapamiętanie najlepszego plecaka do tej pory
        colony_best = max(values)
        if colony_best > best_value:
            best_value = colony_best
            best_items = tuple(sorted(solutions[values.index(colony_best)]))

        # 3. aktualizacja feromonu: najpierw parowanie, potem depozyt
        pheromone = deposit(evaporate(pheromone, params.rho), instance, solutions)

        # 4. statystyki iteracji do wykresów
        history.append(
            IterationStats(
                best_so_far=best_value,
                colony_mean=mean(values),
                colony_min=min(values),
                colony_max=colony_best,
            )
        )

    return SolverResult(best_value, best_items, tuple(history))
