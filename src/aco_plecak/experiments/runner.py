"""Wielokrotne uruchamianie solvera i statystyki wyników."""

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from statistics import mean
from typing import Any

from aco_plecak.core import KnapsackInstance, SolverResult

# Solver: dowolna funkcja (instancja, parametry, ziarno) -> SolverResult
Solver = Callable[[KnapsackInstance, Any, int], SolverResult]


@dataclass(frozen=True)
class RunSummary:
    """Podsumowanie kilku uruchomień solvera na jednej instancji (jedna komórka tabeli)."""

    instance_name: str
    seeds: tuple[int, ...]
    mean_best: float        # średnia z najlepszych wyników
    min_best: int           # najgorszy z najlepszych wyników
    max_best: int           # najlepszy z najlepszych wyników
    results: tuple[SolverResult, ...] # pełne wyniki


def run_repeated(
    solver: Solver,
    instance: KnapsackInstance,
    params: Any,
    seeds: Sequence[int],
) -> RunSummary:
    """Uruchamia solver raz dla każdego ziarna i zbiera 
    statystyki najlepszych wyników."""
    if not seeds:
        raise ValueError("potrzebne jest co najmniej jedno ziarno")

    results = tuple(solver(instance, params, seed) for seed in seeds)
    best_values = [r.best_value for r in results]

    return RunSummary(
        instance_name=instance.name,
        seeds=tuple(seeds),
        mean_best=mean(best_values),
        min_best=min(best_values),
        max_best=max(best_values),
        results=results,
    )
