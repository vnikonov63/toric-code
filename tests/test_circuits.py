
from toric_code.lattice import toric_lattice, twisted_lattice
from toric_code.circuits import memory_circuit


# ============================================================
# Tests for memory_circuit
# ============================================================

def test_memory_circuit_qubits():
    """Check that the memory circuit has the correct number of qubits."""

    L = 3
    lattice = toric_lattice(L)

    circuit = memory_circuit(lattice, p=0.0)

    assert circuit.num_qubits == lattice["n"]


def test_memory_circuit_initialisation():
    """Check that all physical qubits are initialised in the |+> state."""

    L = 3
    lattice = toric_lattice(L)

    circuit = memory_circuit(lattice, p=0.0)

    instructions = list(circuit)
    assert instructions[0].name == "RX"


def test_memory_circuit_stabilizer_measurements():
    """Check the number of star stabilizer measurements."""

    L = 3
    lattice = toric_lattice(L)

    rounds = 3
    circuit = memory_circuit(lattice, p=0.0, rounds=rounds)

    measurements = [
        instruction
        for instruction in circuit
        if instruction.name == "MPP"
    ]

    assert len(measurements) == rounds * len(lattice["stars"])


def test_memory_circuit_detectors():
    """Check the number of detectors in the memory circuit."""

    L = 3
    lattice = toric_lattice(L)

    rounds = 3
    circuit = memory_circuit(lattice, p=0.0, rounds=rounds)

    expected_detectors = rounds * len(lattice["stars"])

    assert circuit.num_detectors == expected_detectors


def test_memory_circuit_observables():
    """Check that the circuit includes all logical X observables."""

    L = 3
    lattice = toric_lattice(L)

    circuit = memory_circuit(lattice, p=0.0)

    assert circuit.num_observables == len(lattice["Xloops"])


def test_memory_circuit_measurement_rounds():
    """Check that the number of measurements increases with the number of rounds."""

    L = 3
    lattice = toric_lattice(L)

    circuit_one_round = memory_circuit(lattice, p=0.0, rounds=1)
    circuit_three_rounds = memory_circuit(lattice, p=0.0, rounds=3)

    assert circuit_one_round.num_measurements == (
        len(lattice["stars"]) + lattice["n"]
    )

    assert circuit_three_rounds.num_measurements == (
        3 * len(lattice["stars"]) + lattice["n"]
    )


# ============================================================
# Tests for twisted memory circuits
# ============================================================

def test_twisted_memory_circuit():
    """Check that a memory circuit can be constructed for a twisted lattice."""

    alpha = 3
    delta = 4
    beta = 2

    lattice = twisted_lattice(alpha, delta, beta)
    circuit = memory_circuit(lattice, p=0.0, rounds=2)

    assert circuit.num_qubits == lattice["n"]
    assert circuit.num_detectors == 2 * len(lattice["stars"])
    assert circuit.num_observables == len(lattice["Xloops"])


