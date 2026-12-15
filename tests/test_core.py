
import numpy as np
import pytest

from toric_code import ToricCode, shortest_loop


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
