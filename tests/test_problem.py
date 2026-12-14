"""Testy modułu problem/: ocena rozwiązań."""

import pytest

from aco_plecak.core import KnapsackInstance
from aco_plecak.problem.evaluation import is_feasible, total_value, total_weight
from aco_plecak.problem.generator import generate_instance


@pytest.fixture
def mini() -> KnapsackInstance:
    """Mały przykład: A(5, 10), B(4, 40), C(6, 30), D(3, 50), C = 10."""
    return KnapsackInstance(
        name="mini",
        values=(10, 40, 30, 50),
        weights=(5, 4, 6, 3),
        capacity=10,
        optimum=90,
    )


def test_value_and_weight_of_optimal_solution(mini):
    # B + D: wartość 40 + 50, waga 4 + 3
    assert total_value(mini, (1, 3)) == 90
    assert total_weight(mini, (1, 3)) == 7


def test_empty_solution(mini):
    assert total_value(mini, ()) == 0
    assert total_weight(mini, ()) == 0
    assert is_feasible(mini, ())


def test_accepts_list_and_tuple(mini):
    assert total_value(mini, [1, 3]) == total_value(mini, (1, 3))


def test_feasible_solution(mini):
    assert is_feasible(mini, (1, 3))


def test_solution_exactly_at_capacity(mini):
    # B + C: waga 4 + 6 = 10, czyli dokładnie pojemność
    assert is_feasible(mini, (1, 2))


def test_overweight_solution(mini):
    # A + B + D: waga 5 + 4 + 3 = 12 > 10
    assert not is_feasible(mini, (0, 1, 3))


def test_duplicate_items(mini):
    assert not is_feasible(mini, (3, 3))


@pytest.mark.parametrize("items", [(4,), (-1,), (0, 10)])
def test_index_out_of_range(mini, items):
    assert not is_feasible(mini, items)


def test_same_seed_gives_same_instance():
    a = generate_instance(20, "uncorrelated", seed=1)
    b = generate_instance(20, "uncorrelated", seed=1)
    assert a == b


def test_different_seeds_give_different_instances():
    a = generate_instance(20, "uncorrelated", seed=1)
    b = generate_instance(20, "uncorrelated", seed=2)
    assert a.weights != b.weights


@pytest.mark.parametrize("kind", ["uncorrelated", "strongly_correlated"])
def test_size_and_ranges(kind):
    inst = generate_instance(50, kind, seed=3, max_weight=1000)
    assert inst.n_items == 50
    assert all(1 <= w <= 1000 for w in inst.weights)
    assert all(v >= 1 for v in inst.values)
    assert inst.optimum is None


def test_strongly_correlated_values():
    inst = generate_instance(30, "strongly_correlated", seed=4, max_weight=1000)
    assert all(v == w + 100 for v, w in zip(inst.values, inst.weights))


def test_same_seed_gives_same_weights_for_both_kinds():
    a = generate_instance(30, "uncorrelated", seed=5)
    b = generate_instance(30, "strongly_correlated", seed=5)
    assert a.weights == b.weights


@pytest.mark.parametrize("ratio", [0.25, 0.5, 1.0])
def test_capacity_is_fraction_of_total_weight(ratio):
    inst = generate_instance(40, "uncorrelated", seed=6, capacity_ratio=ratio)
    assert inst.capacity == int(ratio * sum(inst.weights))


@pytest.mark.parametrize(
    "kwargs",
    [
        {"n_items": 0, "kind": "uncorrelated", "seed": 1},
        {"n_items": 10, "kind": "unknown", "seed": 1},
        {"n_items": 10, "kind": "uncorrelated", "seed": 1, "capacity_ratio": 0},
        {"n_items": 10, "kind": "uncorrelated", "seed": 1, "capacity_ratio": 1.5},
    ],
)
def test_invalid_arguments_raise(kwargs):
    with pytest.raises(ValueError):
        generate_instance(**kwargs)
