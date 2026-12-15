
from toric_code import ToricCode, memory_circuit


# ============================================================
# Tests for memory_circuit
# ============================================================

def test_memory_circuit_qubits():
    """Check that the memory circuit has the correct number of qubits."""

    L = 3
    code = ToricCode(L)

    circuit = memory_circuit(code, p=0.0)

    assert circuit.num_qubits == code.n


def test_memory_circuit_initialisation():
    """Check that all physical qubits are initialised in the |+> state."""

    L = 3
    code = ToricCode(L)

    circuit = memory_circuit(code, p=0.0)

    instructions = list(circuit)
    assert instructions[0].name == "RX"


def test_memory_circuit_observables():
    """Check that the circuit includes all logical X observables."""

    L = 3
    code = ToricCode(L)

    circuit = memory_circuit(code, p=0.0)

    assert circuit.num_observables == len(code.Xloops)


def test_memory_circuit_measurement_rounds():
    """Check that the number of measurements increases with the number of rounds."""

    L = 3
    code = ToricCode(L)

    circuit_one_round = memory_circuit(code, p=0.0, rounds=1)
    circuit_three_rounds = memory_circuit(code, p=0.0, rounds=3)

    assert circuit_one_round.num_measurements == (
        len(code.star_checks) + code.n
    )

    assert circuit_three_rounds.num_measurements == (
        3 * len(code.star_checks) + code.n
    )


# ============================================================
# Tests for twisted memory circuits
# ============================================================

def test_twisted_memory_circuit():
    """Check that a memory circuit can be constructed for a twisted code."""

    alpha = 3
    delta = 4
    beta = 2

    code = ToricCode(alpha, delta, beta)
    circuit = memory_circuit(code, p=0.0, rounds=2)

    assert circuit.num_qubits == code.n
    assert circuit.num_observables == len(code.Xloops)
