
import math

import numpy as np
import pytest

from toric_code import (ToricCode, shortest_loop, geometries, max_twist_distance,
                        best_twists, max_distance, best_parameters,
                        binary_matrix, rank_f2)


# ============================================================
# Tests for the code parameters
# ============================================================

def test_code_parameters():
    """Check n, k and d for a standard L x L torus."""

    L = 3
    code = ToricCode(L)

    assert code.n == 2 * L * L
    assert code.k == 2
    assert code.d == L
    assert code.code_parameters() == f"[[{2 * L * L}, 2, {L}]]"


def test_square_default():
    """Check that ToricCode(L) is the square L x L torus with no twist."""

    code = ToricCode(4)

    assert code.alpha == 4
    assert code.delta == 4
    assert code.beta == 0


def test_beta_reduced_modulo_delta():
    """Check that shifting by delta rows is the same as no shift."""

    assert ToricCode(3, 5, 5).beta == 0
    assert ToricCode(3, 5, 7).beta == 2


def test_rejects_distance_one():
    """Check that geometries where a check would repeat a qubit are refused."""

    with pytest.raises(ValueError):
        ToricCode(1, 6, 0)


# ============================================================
# Tests for the stabilizers and logical loops
# ============================================================

def test_check_sizes():
    """Check the number and size of the stabilizers."""

    code = ToricCode(4, 5, 2)

    assert len(code.star_checks) == code.N
    assert len(code.plaquette_checks) == code.N

    assert all(len(star) == 4 for star in code.star_checks)
    assert all(len(plaquette) == 4 for plaquette in code.plaquette_checks)


def test_check_indices_in_range():
    """Check that all stabilizer qubit indices are valid."""

    code = ToricCode(4, 5, 2)

    assert all(0 <= q < code.n for star in code.star_checks for q in star)
    assert all(0 <= q < code.n for plaquette in code.plaquette_checks for q in plaquette)


def test_two_logical_loops_each():
    """Check that the code carries two logical X and two logical Z loops."""

    code = ToricCode(3, 4, 2)

    assert len(code.Xloops) == 2
    assert len(code.Zloops) == 2


# ============================================================
# Tests for the binary check matrices
# ============================================================

def test_matrix_shapes():
    """Check the shapes of the check and logical matrices."""

    code = ToricCode(3, 4, 2)

    assert code.HX.shape == (code.N, code.n)
    assert code.HZ.shape == (code.N, code.n)
    assert code.LX.shape == (2, code.n)
    assert code.LZ.shape == (2, code.n)


def test_matrices_match_supports():
    """Check that each matrix row marks exactly the qubits of its support."""

    code = ToricCode(3, 4, 2)

    for matrix, supports in [
        (code.HX, code.star_checks),
        (code.HZ, code.plaquette_checks),
        (code.LX, code.Xloops),
        (code.LZ, code.Zloops),
    ]:
        for row, support in enumerate(supports):
            assert np.flatnonzero(matrix[row]).tolist() == sorted(set(support))


# ============================================================
# Tests for the coordinate helpers
# ============================================================

def test_qubit_ranges():
    """Check that horizontal and vertical qubits partition the index range."""

    code = ToricCode(3, 4, 2)

    assert code.horizontal_qubits == list(range(code.N))
    assert code.vertical_qubits == list(range(code.N, code.n))


def test_edge_inverts_h_and_v():
    """Check that edge(q) recovers the kind and coordinates of qubit q."""

    code = ToricCode(3, 4, 2)

    for i, j in code.vertices:
        assert code.edge(code.h(i, j)) == ("h", i, j)
        assert code.edge(code.v(i, j)) == ("v", i, j)


def test_twist_wraps_right_to_left():
    """Check that walking off the right edge comes back beta rows lower."""

    code = ToricCode(3, 5, 2)

    # (x, y) is glued to (x + alpha, y + beta).
    assert code.vertex(3, 2) == code.vertex(0, 0)
    assert code.vertex(0, 0) == code.vertex(-3, -2)

    # Walking off the right edge lands beta rows lower.
    assert code.vertex(3, 0) == code.vertex(0, -2)


def test_stars_and_plaquettes_of_a_qubit():
    """Check that every qubit sits in exactly two stars and two plaquettes."""

    code = ToricCode(3, 4, 2)

    for q in range(code.n):
        assert len(code.stars_of(q)) == 2
        assert len(code.plaquettes_of(q)) == 2


def test_ends_match_stars():
    """Check that the endpoints of a qubit are the two stars containing it."""

    code = ToricCode(3, 4, 2)

    for q in range(code.n):
        assert sorted(code.ends[q]) == code.stars_of(q)


# ============================================================
# Tests for shortest_loop
# ============================================================

def test_shortest_loop_matches_attribute():
    """Check that code.d is the shortest loop for its parameters."""

    code = ToricCode(4, 8, 4)

    assert code.d == shortest_loop(4, 8, 4)


def test_shortest_loop_degenerate():
    """Check that the formula still answers for geometries ToricCode refuses."""

    assert shortest_loop(1, 6, 0) == 1


def test_distance_standard_torus():
    """Check the distance of a standard periodic torus."""

    assert shortest_loop(5, 5, 7) == 5


def test_distance_zero_twist():
    """Check the distance when there is no twist."""

    assert shortest_loop(5, 10, 0) == 5


def test_distance_twisted_torus():
    """Check the distance for a twisted torus."""

    assert shortest_loop(5, 10, 5) == 10


def test_distance_multiple_crossings():
    """Check that cycles with multiple boundary crossings are considered."""

    assert shortest_loop(5, 20, 10) == 10


def test_distance_matches_code():
    """Check that ToricCode reports the same distance as shortest_loop."""

    for alpha, delta, beta in [(5, 5, 0), (5, 10, 5), (4, 8, 4), (2, 5, 2)]:
        assert ToricCode(alpha, delta, beta).d == shortest_loop(alpha, delta, beta)


# ============================================================
# Tests for binary_matrix
# ============================================================

def test_binary_matrix():
    """Check that stabilizer supports are correctly converted into a binary matrix."""

    supports = [[0, 1, 2], [1, 2, 2]]
    matrix = binary_matrix(supports, 4)

    expected = np.array([
        [1, 1, 1, 0],
        [0, 1, 0, 0],
    ], dtype=np.uint8)

    assert np.array_equal(matrix, expected)


# ============================================================
# Tests for rank_f2
# ============================================================

def test_rank_f2():
    """Check that the rank is correctly calculated over F_2."""

    matrix = np.array([
        [1, 0, 1],
        [0, 1, 1],
        [1, 1, 0],
    ])

    assert rank_f2(matrix) == 2


# ============================================================
# Tests for the code structure
# ============================================================

# Square, rectangular and twisted geometries.
GEOMETRIES = [(3, 3, 0), (4, 4, 0), (2, 5, 0), (3, 3, 1), (4, 8, 4)]


@pytest.fixture(params=GEOMETRIES, ids=lambda g: f"alpha{g[0]}-delta{g[1]}-beta{g[2]}")
def code(request):
    """A toric code for each geometry under test."""

    return ToricCode(*request.param)


def test_two_logical_operators_of_each_type(code):
    """Check that the code contains two logical X and two logical Z operators."""

    assert code.LX.shape[0] == 2
    assert code.LZ.shape[0] == 2


def test_stars_commute_with_plaquettes(code):
    """Check that X-type and Z-type stabilizers commute."""

    assert not np.any((code.HX @ code.HZ.T) % 2)


def test_stars_commute_with_logical_z(code):
    """Check that X-type stabilizers commute with the logical Z operators."""

    assert not np.any((code.HX @ code.LZ.T) % 2)


def test_plaquettes_commute_with_logical_x(code):
    """Check that Z-type stabilizers commute with the logical X operators."""

    assert not np.any((code.HZ @ code.LX.T) % 2)


def test_logical_commutation_relations(code):
    """Check that logical X_i and Z_j anticommute exactly when i equals j."""

    logical_commutation = (code.LX @ code.LZ.T) % 2

    assert np.array_equal(logical_commutation, np.eye(2, dtype=np.uint8))


def test_stabilizer_ranks(code):
    """Check that each stabilizer type has exactly one dependency."""

    assert rank_f2(code.HX) == code.N - 1
    assert rank_f2(code.HZ) == code.N - 1


def test_number_of_logical_qubits(code):
    """Check that the stabilizer ranks leave two encoded logical qubits."""

    k = code.n - rank_f2(code.HX) - rank_f2(code.HZ)

    assert code.n == 2 * code.N
    assert k == 2


# ============================================================
# Tests for the largest reachable distance
# ============================================================

def test_geometries_use_all_qubits():
    """Check that every geometry returned for n uses exactly n physical qubits."""

    for n in range(2, 101, 2):
        for alpha, delta in geometries(n):
            assert 2 * alpha * delta == n


def test_geometries_rejects_odd_n():
    """Check that an odd number of qubits is impossible: every vertex owns two edges."""

    with pytest.raises(ValueError):
        geometries(7)


def test_mirror_twists_give_the_same_distance():
    """Check that beta and delta - beta are mirror images of each other."""

    for alpha in range(1, 8):
        for delta in range(1, 20):
            for beta in range(delta):
                assert (shortest_loop(alpha, delta, beta)
                        == shortest_loop(alpha, delta, (delta - beta) % delta))


def test_best_twists_reach_the_maximum():
    """Check that best_twists returns exactly the twists reaching the maximum."""

    for alpha in range(1, 6):
        for delta in range(1, 16):
            best = max_twist_distance(alpha, delta)
            twists = best_twists(alpha, delta)

            assert twists
            assert all(shortest_loop(alpha, delta, b) == best for b in twists)
            assert all(shortest_loop(alpha, delta, b) < best
                       for b in range(delta) if b not in twists)


def test_best_parameters_reach_the_maximum():
    """Check that best_parameters returns exactly the triples reaching the maximum."""

    for n in range(2, 101, 2):
        best = max_distance(n)
        winners = best_parameters(n)

        assert winners
        assert all(shortest_loop(*triple) == best for triple in winners)

        every = [(alpha, delta, beta) for alpha, delta in geometries(n)
                 for beta in range(delta)]

        assert sorted(winners) == sorted(t for t in every
                                         if shortest_loop(*t) == best)


def test_distance_is_bounded_by_the_square_root():
    """Check d <= isqrt(n), and that the bound is missed by at most one."""

    for n in range(4, 201, 2):
        assert max_distance(n) <= math.isqrt(n)
        assert math.isqrt(n) - max_distance(n) <= 1
