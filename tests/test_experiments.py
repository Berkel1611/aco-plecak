"""Testy modułu experiments/: runner."""

import random

import pytest

from aco_plecak.core import IterationStats, KnapsackInstance, SolverResult
from aco_plecak.experiments.runner import run_repeated
from aco_plecak.problem.evaluation import total_value
from aco_plecak.problem.generator import generate_instance


def random_solver(instance: KnapsackInstance, params, seed: int) -> SolverResult:
    """Udawany solver: wkłada przedmioty w losowej kolejności, dopóki się mieszczą."""
    rng = random.Random(seed)
    order = list(range(instance.n_items))
    rng.shuffle(order)
    items, load = [], 0
    for i in order:
        if load + instance.weights[i] <= instance.capacity:
            items.append(i)
            load += instance.weights[i]
    value = total_value(instance, items)
    stats = IterationStats(value, float(value), value, value)
    return SolverResult(value, tuple(items), (stats,))


def fixed_solver(values):
    """Udawany solver zwracający z góry zadane wartości, kolejno dla ziaren 0, 1, 2…"""
    def solver(instance, params, seed):
        v = values[seed]
        return SolverResult(v, (), (IterationStats(v, float(v), v, v),))
    return solver


def test_statistics_are_computed_correctly():
    inst = KnapsackInstance("x", (1,), (1,), 1)
    summary = run_repeated(fixed_solver([10, 20, 30]), inst, None, seeds=[0, 1, 2])
    assert summary.mean_best == 20
    assert summary.min_best == 10
    assert summary.max_best == 30
    assert len(summary.results) == 3


def test_summary_keeps_instance_name_and_seeds():
    inst = generate_instance(20, "uncorrelated", seed=1)
    summary = run_repeated(random_solver, inst, None, seeds=range(5))
    assert summary.instance_name == inst.name
    assert summary.seeds == (0, 1, 2, 3, 4)


def test_same_seeds_give_same_summary():
    inst = generate_instance(30, "strongly_correlated", seed=2)
    a = run_repeated(random_solver, inst, None, seeds=range(10))
    b = run_repeated(random_solver, inst, None, seeds=range(10))
    assert a == b


def test_no_seeds_raises():
    inst = KnapsackInstance("x", (1,), (1,), 1)
    with pytest.raises(ValueError):
        run_repeated(random_solver, inst, None, seeds=[])
