import math

import numpy as np
import pytest

from toric_code import shortest_loop, geometries, max_distance, best_parameters
from toric_code.experiments import exhaustive_distance_list
from toric_code.experiments import max_distance_per_geometry
from toric_code.experiments import max_distance_geometry_share
from toric_code.experiments import threshold_estimation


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


# ============================================================
# Tests for the threshold estimation
# ============================================================

def curve(alpha, delta, beta, d, rates, shots=10_000):
    """Records of one geometry, as calculate_logical_error_rates returns them.

    The rates are given against the error rates they were measured at, so a
    curve can be written down by hand and crossed with another one.
    """

    return [
        {
            'alpha': alpha, 'delta': delta, 'beta': beta,
            'n': 2 * alpha * delta, 'k': 2, 'd': d,
            'p': p, 'q': 0.0,
            'rate': rate,
            'errors': int(round(rate * shots)), 'shots': shots,
            'max_shots': shots, 'max_errors': shots,
        }
        for p, rate in sorted(rates.items())
    ]


def test_a_zero_rate_counts_as_one_failure():
    """Check that a point with no failure is floored, not left on zero."""

    seen, = curve(3, 3, 0, 3, {0.01: 0.0}, shots=5_000)
    missed, = curve(3, 3, 0, 3, {0.01: 0.004}, shots=5_000)

    assert threshold_estimation.failure_rate(seen) == 1 / 5_000
    assert threshold_estimation.failure_rate(missed) == 0.004


def test_the_crossing_sits_between_the_sampled_points():
    """Check that the crossing is bracketed by the two points that straddle it."""

    small = curve(3, 3, 0, 3, {0.08: 0.10, 0.10: 0.20, 0.12: 0.30})
    large = curve(5, 5, 0, 5, {0.08: 0.05, 0.10: 0.19, 0.12: 0.35})

    crossings = threshold_estimation.pairwise_crossings(small + large)

    assert len(crossings) == 1

    crossing, = crossings

    assert 0.10 < crossing['p'] < 0.12
    assert crossing['small'][-1] == 3
    assert crossing['large'][-1] == 5

    assert threshold_estimation.threshold_band(small + large) == (
        crossing['p'], crossing['p'])


def test_two_codes_of_the_same_distance_do_not_cross():
    """Check that a pair of equal distance is left out, however its curves run."""

    one = curve(3, 3, 0, 3, {0.08: 0.10, 0.10: 0.20, 0.12: 0.30})
    other = curve(2, 9, 1, 3, {0.08: 0.05, 0.10: 0.19, 0.12: 0.35})

    assert threshold_estimation.pairwise_crossings(one + other) == []
    assert threshold_estimation.threshold_band(one + other) is None


def test_the_band_spans_the_extreme_crossings():
    """Check that the band ends at the lowest and the highest pairwise crossing."""

    d3 = curve(3, 3, 0, 3, {0.08: 0.10, 0.10: 0.20, 0.12: 0.30, 0.14: 0.38})
    d5 = curve(5, 5, 0, 5, {0.08: 0.05, 0.10: 0.19, 0.12: 0.35, 0.14: 0.44})
    d7 = curve(7, 7, 0, 7, {0.08: 0.02, 0.10: 0.14, 0.12: 0.29, 0.14: 0.48})

    records = d3 + d5 + d7

    crossings = [crossing['p']
                 for crossing in threshold_estimation.pairwise_crossings(records)]

    assert len(crossings) == 3                  # one for each pair of distances
    assert crossings == sorted(crossings)
    assert threshold_estimation.threshold_band(records) == (crossings[0],
                                                            crossings[-1])


def test_a_sweep_below_the_threshold_reports_no_band():
    """Check that curves which never cross give no estimate rather than a wrong one."""

    small = curve(3, 3, 0, 3, {0.01: 0.010, 0.02: 0.030, 0.03: 0.060})
    large = curve(5, 5, 0, 5, {0.01: 0.001, 0.02: 0.006, 0.03: 0.020})

    assert threshold_estimation.pairwise_crossings(small + large) == []
    assert threshold_estimation.threshold_band(small + large) is None
