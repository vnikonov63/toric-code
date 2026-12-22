import math

import numpy as np
import pytest

from toric_code import shortest_loop, geometries, max_distance, best_parameters
from toric_code.experiments import exhaustive_distance_list
from toric_code.experiments import max_distance_per_geometry
from toric_code.experiments import max_distance_geometry_share


# ============================================================
# Tests for the distance experiments
# ============================================================

@pytest.fixture
def physical_qubits():
    """A number of qubits with plenty of divisor pairs, but small enough to be quick."""

    return 120


def test_grid_has_one_row_per_geometry(physical_qubits):
    """Check that the grid is as wide as the largest delta and as tall as the geometries."""

    lattices, grid = exhaustive_distance_list.calculate_distances(physical_qubits)

    assert lattices == geometries(physical_qubits)
    assert grid.shape == (len(lattices), max(delta for _, delta in lattices))


def test_grid_holds_the_distances(physical_qubits):
    """Check each entry against shortest_loop, and that the rest of the row is NaN."""

    lattices, grid = exhaustive_distance_list.calculate_distances(physical_qubits)

    for row, (alpha, delta) in enumerate(lattices):
        for beta in range(delta):
            assert grid[row, beta] == shortest_loop(alpha, delta, beta)

        assert np.isnan(grid[row, delta:]).all()


def test_the_marked_cells_hold_the_largest_distance(physical_qubits):
    """Check that the optima marked on the figure are the largest entries of the grid."""

    lattices, grid = exhaustive_distance_list.calculate_distances(physical_qubits)
    rows = {lattice: row for row, lattice in enumerate(lattices)}

    best = max_distance(physical_qubits)

    assert np.nanmax(grid) == best

    optima = best_parameters(physical_qubits)

    assert optima
    assert all(grid[rows[(alpha, delta)], beta] == best for alpha, delta, beta in optima)


def test_max_distances_sweep_is_even_and_matches_the_search():
    """Check the sweep against max_distance, and that it stays under the square root."""

    sizes, distances = max_distance_per_geometry.calculate_max_distances(200)

    assert sizes == list(range(2, 201, 2))
    assert len(distances) == len(sizes)

    for n, d in zip(sizes, distances):
        assert d == max_distance(n)
        assert d <= math.isqrt(n)


def test_optimum_percentages_match_the_search():
    """Check the shares against best_parameters, and the d - 1 rule where d = sqrt(n)."""

    sizes, percentages, distances = max_distance_geometry_share.calculate_optimum_percentages(200)

    assert sizes == list(range(2, 201, 2))

    for n, percentage, d in zip(sizes, percentages, distances):
        available = sum(delta for _, delta in geometries(n))

        assert d == max_distance(n)
        assert 0 < percentage <= 100
        assert percentage == pytest.approx(100 * len(best_parameters(n)) / available)

        if d * d == n:
            assert percentage == pytest.approx(100 * (d - 1) / available)
