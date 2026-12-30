import math

import numpy as np
import pytest

from toric_code import (ToricCode, shortest_loop, geometries, max_distance,
                        best_parameters)
from toric_code.experiments import exhaustive_distance_list
from toric_code.experiments import exhaustive_logical_error_rate
from toric_code.experiments import max_distance_per_geometry
from toric_code.experiments import max_distance_geometry_share
from toric_code.experiments import noisy_vs_clean_checks_per_code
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
    """Records of one geometry, built from a dict of error rates."""

    return [
        {
            'alpha': alpha, 'delta': delta, 'beta': beta,
            'n': 2 * alpha * delta, 'k': 2, 'd': d,
            'p': p,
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


def test_curves_that_saturate_together_do_not_cross_twice():
    """Check that only the first crossing counts, not the noise beyond it."""

    # The pair crosses near 10%, then touches again far above the threshold.
    small = curve(3, 3, 0, 3, {0.08: 0.20, 0.12: 0.30, 0.14: 0.71, 0.16: 0.72})
    large = curve(5, 5, 0, 5, {0.08: 0.15, 0.12: 0.40, 0.14: 0.70, 0.16: 0.73})

    crossings = threshold_estimation.pairwise_crossings(small + large)

    assert len(crossings) == 1
    assert 0.08 < crossings[0]['p'] < 0.12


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


# ============================================================
# Tests for the noisy against clean checks on one code
# ============================================================

@pytest.fixture(scope="module")
def one_code_sweep():
    """The smallest sweep the experiment can do, sampled once for every test."""

    return noisy_vs_clean_checks_per_code.calculate_failure_by_round(
        (3, 3, 0), p=0.05, max_shots=200, max_errors=200, batch=200)


def test_the_sweep_stops_at_the_code_distance(one_code_sweep):
    """Check that each model is sampled once per round, up to d rounds."""

    code, curves = one_code_sweep

    assert set(curves) == {'perfect', 'noisy'}

    for points in curves.values():
        assert [point['rounds'] for point in points] == list(range(1, code.d + 1))


def test_the_number_of_rounds_can_be_chosen():
    """Check that a fixed number of rounds replaces the distance everywhere."""

    code, curves = noisy_vs_clean_checks_per_code.calculate_failure_by_round(
        (3, 3, 0), p=0.05, max_shots=200, max_errors=200, batch=200,
        syndrome_extraction_rounds=4)

    for points in curves.values():
        assert [point['rounds'] for point in points] == [1, 2, 3, 4]

    assert "after 4 rounds" in noisy_vs_clean_checks_per_code.failure_line(
        code, curves)


def test_the_checks_are_as_noisy_as_the_data(one_code_sweep):
    """Check that only q separates the two models, and that it tracks p."""

    _, curves = one_code_sweep

    assert {point['q'] for point in curves['perfect']} == {0.0}
    assert {point['q'] for point in curves['noisy']} == {0.05}


def test_the_reported_failure_is_the_one_after_d_rounds(one_code_sweep):
    """Check that the headline quotes the last round, not an intermediate one."""

    code, curves = one_code_sweep
    line = noisy_vs_clean_checks_per_code.failure_line(code, curves)

    assert f"d = {code.d}" in line

    for checks, points in curves.items():
        assert f"{points[-1]['rate'] * 100:.3g}% with {checks} checks" in line


def test_an_unknown_scale_is_refused(one_code_sweep):
    """Check that a misspelled scale fails loudly instead of drawing something odd."""

    code, curves = one_code_sweep

    with pytest.raises(ValueError):
        noisy_vs_clean_checks_per_code.plot_failure_by_round(
            code, 0.05, curves, yscale="logarithmic")


def test_the_percentages_can_be_chosen(one_code_sweep, monkeypatch):
    """Check that the chosen percentages, and only those, label the failure axis."""

    plt = noisy_vs_clean_checks_per_code.plt
    monkeypatch.setattr(plt, "show", lambda: None)

    code, curves = one_code_sweep

    noisy_vs_clean_checks_per_code.plot_failure_by_round(
        code, 0.05, curves, yticks=[0, 0.1, 0.2])

    fig = plt.gcf()
    fig.canvas.draw()
    ax, = fig.axes
    labels = [label.get_text() for label in ax.get_yticklabels()]
    plt.close(fig)

    assert labels == ["0%", "10%", "20%"]
    assert ax.get_ylim() == pytest.approx((-0.008, 0.208))


@pytest.mark.parametrize("yticks, yscale", [
    ([0, 2, 4], "linear"),                      # percent instead of rates
    ([0.02], "linear"),                         # no range to draw
    ([0, 0.1], "log"),                          # log of zero
])
def test_impossible_percentages_are_refused(yticks, yscale):
    """Check that percentages the axis cannot show fail loudly."""

    with pytest.raises(ValueError):
        noisy_vs_clean_checks_per_code.fix_percentages(None, yticks, yscale)


# ============================================================
# Tests for the exhaustive logical error rate
# ============================================================

@pytest.fixture(scope="module")
def small_grid():
    """Every code on 24 qubits, sampled once for every test."""

    return exhaustive_logical_error_rate.calculate_error_rates(
        24, p=0.05, q="p", rounds=2, max_shots=200, max_errors=200, batch=200)


def test_the_grid_covers_every_geometry_and_twist(small_grid):
    """Check that the grid has a row per geometry and a column per twist."""

    lattices, grid, cells = small_grid

    assert grid.shape == (len(lattices), max(delta for _, delta in lattices))

    for cell in cells:
        assert grid[cell['row'], cell['beta']] == cell['rate']


def test_undefined_and_degenerate_cells_stay_empty(small_grid):
    """Check that twists past delta, and those giving distance 1, are NaN."""

    lattices, grid, _ = small_grid

    for row, (alpha, delta) in enumerate(lattices):
        for beta in range(grid.shape[1]):
            defined = beta < delta and shortest_loop(alpha, delta, beta) >= 2

            assert np.isnan(grid[row, beta]) != defined


def test_the_circuit_is_the_same_in_every_cell(small_grid):
    """Check that only the lattice varies, never the circuit the cells share."""

    _, _, cells = small_grid

    assert {cell['q'] for cell in cells} == {0.05}
    assert {cell['rounds'] for cell in cells} == {2}


def test_a_misspelled_circuit_is_refused():
    """Check that a bad q or round count fails before anything is sampled."""

    for rounds in (0, -1, "distance"):
        with pytest.raises(ValueError):
            exhaustive_logical_error_rate.calculate_error_rates(24, rounds=rounds)

    with pytest.raises(ValueError):
        exhaustive_logical_error_rate.calculate_error_rates(24, q="data")


def test_d_rounds_gives_each_code_its_own_distance():
    """Check that rounds="d" is resolved per lattice, not once for the grid."""

    _, _, cells = exhaustive_logical_error_rate.calculate_error_rates(
        24, p=0.05, q="p", rounds="d", max_shots=200, max_errors=200,
        batch=200)

    assert len({cell['d'] for cell in cells}) > 1    # the grid is not uniform

    for cell in cells:
        assert cell['rounds'] == cell['d']


def test_the_winner_is_the_lowest_rate():
    """Check that the best cell is simply the one that failed least."""

    def cell(rate):
        return {'alpha': 1, 'delta': 2, 'beta': 0, 'row': 0, 'd': 2,
                'rate': rate, 'errors': 1, 'shots': 10_000}

    lowest = cell(0.01)

    assert exhaustive_logical_error_rate.best_cell(
        [cell(0.5), cell(0.02), lowest]) is lowest
    assert exhaustive_logical_error_rate.best_cell([]) is None
