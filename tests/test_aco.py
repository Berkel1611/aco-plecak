"""Testy modułu aco/: parametry, heurystyka, budowa rozwiązania."""

import random
from collections import Counter

import pytest

from aco_plecak.aco.construction import attractiveness, construct_solution
from aco_plecak.aco.heuristics import value_per_weight
from aco_plecak.aco.params import ACOParams
from aco_plecak.core import KnapsackInstance
from aco_plecak.problem.evaluation import is_feasible
from aco_plecak.problem.generator import generate_instance

@pytest.fixture
def mini() -> KnapsackInstance:
    """Mały przykład z dokumentu: A(5, 10), B(4, 40), C(6, 30), D(3, 50), C = 10."""
    return KnapsackInstance("mini", (10, 40, 30, 50), (5, 4, 6, 3), 10, optimum=90)


# --- parametry ---


def test_default_params_are_valid():
    params = ACOParams()
    assert params.n_ants == 20
    assert params.rho == 0.1


@pytest.mark.parametrize(
    "kwargs",
    [{"n_ants": 0}, {"n_iterations": 0}, {"alpha": -1}, {"beta": -1},
     {"rho": 0}, {"rho": 1.5}, {"initial_pheromone": 0}],
)
def test_invalid_params_raise(kwargs):
    with pytest.raises(ValueError):
        ACOParams(**kwargs)


# --- heurystyka ---


def test_value_per_weight(mini):
    assert value_per_weight(mini) == pytest.approx((2.0, 10.0, 5.0, 50 / 3))


# --- atrakcyjność ---


def test_attractiveness_formula():
    # τ^α · η^β: 2^1 · 3^2 = 18, 1^1 · 4^2 = 16
    assert attractiveness((2.0, 1.0), (3.0, 4.0), alpha=1, beta=2) == pytest.approx((18, 16))


def test_attractiveness_beta_zero_ignores_heuristic():
    assert attractiveness((2.0, 5.0), (3.0, 4.0), alpha=1, beta=0) == pytest.approx((2, 5))


# --- budowa rozwiązania ---


def test_solution_is_feasible_and_maximal(mini):
    scores = attractiveness([1.0] * 4, value_per_weight(mini), alpha=1, beta=1)
    rng = random.Random(0)
    for _ in range(200):
        items = construct_solution(mini, scores, rng)
        assert is_feasible(mini, items)
        # plecak jest „pełny”: żaden niewzięty przedmiot już się nie zmieści
        free = mini.capacity - sum(mini.weights[i] for i in items)
        assert all(mini.weights[i] > free for i in range(mini.n_items) if i not in items)


def test_same_seed_gives_same_solution():
    inst = generate_instance(50, "uncorrelated", seed=1)
    scores = attractiveness([1.0] * inst.n_items, value_per_weight(inst), 1, 2)
    a = construct_solution(inst, scores, random.Random(7))
    b = construct_solution(inst, scores, random.Random(7))
    assert a == b


def test_first_choice_follows_scores(mini):
    # przykład z dokumentu: P(D) ≈ 49%, P(B) ≈ 30%, P(C) ≈ 15%, P(A) ≈ 6%
    scores = attractiveness([1.0] * 4, value_per_weight(mini), alpha=1, beta=1)
    rng = random.Random(0)
    first = Counter(construct_solution(mini, scores, rng)[0] for _ in range(5000))
    total = sum(scores)
    for item in range(4):
        assert first[item] / 5000 == pytest.approx(scores[item] / total, abs=0.03)


def test_zero_scores_still_build_solution(mini):
    items = construct_solution(mini, (0.0, 0.0, 0.0, 0.0), random.Random(0))
    assert items
    assert is_feasible(mini, items)


def test_nothing_fits_gives_empty_solution():
    inst = KnapsackInstance("tiny", (5, 5), (10, 20), capacity=3)
    assert construct_solution(inst, (1.0, 1.0), random.Random(0)) == ()
