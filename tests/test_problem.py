"""Testy modułu problem/: ocena rozwiązań."""

import pytest

from aco_plecak.core import KnapsackInstance
from aco_plecak.problem.evaluation import is_feasible, total_value, total_weight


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
