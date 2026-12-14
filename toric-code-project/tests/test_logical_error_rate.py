
from toric_code.lattice import toric_lattice
from toric_code.logical_error_rate import logical_error_rate
from toric_code.circuits import memory_circuit

# ============================================================
# Tests for logical_error_rate
# ============================================================

def test_logical_error_rate_without_noise():
    """Check that the logical error rate is zero in the absence of noise."""

    L = 3
    lattice = toric_lattice(L)

    circuit = memory_circuit(lattice, p=0.0, q=0.0, rounds=2)

    p_L = logical_error_rate(
        circuit,
        max_shots=100,
        seed=123,
    )

    assert p_L == 0.0


def test_logical_error_rate_range():
    """Check that the logical error rate is between zero and one."""

    L = 3
    lattice = toric_lattice(L)

    circuit = memory_circuit(lattice, p=0.01, q=0.0, rounds=2)

    p_L = logical_error_rate(
        circuit,
        max_shots=100,
        seed=123,
    )

    assert 0.0 <= p_L <= 1.0