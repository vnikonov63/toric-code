
import numpy as np

from toric_code.lattice import toric_lattice
from toric_code.binary import binary_matrix, rank_f2, check_code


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
# Tests for check_code
# ============================================================

def test_check_code():
    """Check the stabilizer ranks and number of logical qubits of the toric code."""

    L = 3
    lattice = toric_lattice(L)

    result = check_code(lattice)

    assert result["n"] == 2 * L**2
    assert result["rank_A"] == L**2 - 1
    assert result["rank_B"] == L**2 - 1
    assert result["k"] == 2
