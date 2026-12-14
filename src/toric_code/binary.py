import numpy as np

# ============================================================
# BINARY MATRIX CONSTRUCTION
# ============================================================

def binary_matrix(supports, n):
    """Convert operator supports into a binary matrix.

    Each row represents one operator and each column represents one edge.
    An edge appearing twice in a support cancels modulo 2.
    """

    matrix = np.zeros((len(supports), n), dtype=np.uint8)

    for row, edges in enumerate(supports):
        for edge in edges:
            if not 0 <= edge < n:
                raise ValueError(
                    f"Edge index {edge} is outside the range 0 to {n - 1}."
                )

            matrix[row, edge] ^= 1

    return matrix

# ============================================================
# RANK OVER F2 
# ============================================================

def rank_f2(matrix):
    """Calculate the rank of a matrix over the binary field GF(2)."""

    matrix = np.asarray(matrix, dtype=np.uint8).copy() % 2

    n_rows, n_columns = matrix.shape
    rank = 0

    for column in range(n_columns):

        pivots = np.flatnonzero(matrix[rank:, column])

        if len(pivots) == 0:
            continue

        pivot = rank + pivots[0]

        matrix[[rank, pivot]] = matrix[[pivot, rank]]

        for row in range(rank + 1, n_rows):
            if matrix[row, column] != 0:
                matrix[row] ^= matrix[rank]

        rank += 1

        if rank == n_rows:
            break

    return rank

# ============================================================
# COMMUTATION RELATIONS
# ============================================================

def check_code(lattice):
    """Check commutation relations and calculate the number of logical qubits.

    Assumes two independent logical X operators and two independent
    logical Z operators, paired in the order given by the lattice.
    """

    n = lattice["n"]

    A = binary_matrix(lattice["stars"], n)
    B = binary_matrix(lattice["faces"], n)
    Xloops = binary_matrix(lattice["Xloops"], n)
    Zloops = binary_matrix(lattice["Zloops"], n)

    # Check the number of logical operators.
    if Xloops.shape[0] != 2 or Zloops.shape[0] != 2:
        raise ValueError("The code must contain two logical X and two logical Z operators.")

    # X-type and Z-type stabilizers must commute.
    if np.any((A @ B.T) % 2):
        raise ValueError("Star and face stabilizers do not all commute.")

    # X-type stabilizers must commute with logical Z operators.
    if np.any((A @ Zloops.T) % 2):
        raise ValueError("Star stabilizers do not commute with logical Z operators.")

    # Z-type stabilizers must commute with logical X operators.
    if np.any((B @ Xloops.T) % 2):
        raise ValueError("Face stabilizers do not commute with logical X operators.")

    # Logical X and Z operators must have the expected
    # commutation and anticommutation relations.
    logical_commutation = (Xloops @ Zloops.T) % 2

    expected_commutation = np.eye(2, dtype=np.uint8)

    if not np.array_equal(logical_commutation, expected_commutation):
        raise ValueError(
            "Logical X and Z operators have incorrect commutation relations."
        )

    # Calculate the ranks of the stabilizer matrices.
    rank_A = rank_f2(A)
    rank_B = rank_f2(B)

    # Calculate the number of encoded logical qubits.
    k = n - rank_A - rank_B

    if k != 2:
        raise ValueError(
            f"Expected two logical qubits, but the stabilizer ranks give k = {k}."
        )

    return {
        "n": n,
        "rank_A": rank_A,
        "rank_B": rank_B,
        "k": k,
        "logical_commutation": logical_commutation,
    }
