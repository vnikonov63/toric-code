
import stim

from toric_code.lattice import toric_lattice
from toric_code.feedback import toric_targets, toric_pauli, toric_ground_circuit, toric_syndrome


# ============================================================
# Test helpers
# ============================================================

def make_lattice():
    """Create a 2x2 toric lattice."""

    return toric_lattice(2)


def make_simulator():
    """Create a Stim tableau simulator."""

    return stim.TableauSimulator(seed=123)


# ============================================================
# Tests for toric_targets
# ============================================================

def test_toric_targets_x():
    """Check that X targets are correctly constructed."""

    targets = toric_targets("X", [0, 2])

    assert targets == [
        stim.target_x(0),
        stim.target_combiner(),
        stim.target_x(2),
    ]


def test_toric_targets_z():
    """Check that Z targets are correctly constructed."""

    targets = toric_targets("Z", [1, 3])

    assert targets == [
        stim.target_z(1),
        stim.target_combiner(),
        stim.target_z(3),
    ]


def test_toric_targets_single_edge():
    """Check that a single edge does not require a combiner."""

    targets = toric_targets("X", [2])

    assert targets == [stim.target_x(2)]


# ============================================================
# Tests for toric_pauli
# ============================================================

def test_toric_pauli_x():
    """Check that X operators are applied to the correct edges."""

    pauli = toric_pauli(make_lattice(), "X", [0, 2])

    assert pauli == stim.PauliString("XIXIIIII")


def test_toric_pauli_z():
    """Check that Z operators are applied to the correct edges."""

    pauli = toric_pauli(make_lattice(), "Z", [1, 3])

    assert pauli == stim.PauliString("IZIZIIII")


def test_toric_pauli_empty():
    """Check that an empty support produces the identity."""

    pauli = toric_pauli(make_lattice(), "X", [])

    assert pauli == stim.PauliString("IIIIIIII")


# ============================================================
# Tests for toric_ground_circuit
# ============================================================

def test_toric_ground_circuit_zero():
    """Check ground-state preparation starting from |0>."""

    circuit = toric_ground_circuit(make_lattice(), "0")

    assert isinstance(circuit, stim.Circuit)
    assert circuit[0] == stim.Circuit("RZ 0 1 2 3 4 5 6 7")[0]


def test_toric_ground_circuit_plus():
    """Check ground-state preparation starting from |+>."""

    circuit = toric_ground_circuit(make_lattice(), "+")

    assert isinstance(circuit, stim.Circuit)
    assert circuit[0] == stim.Circuit("RX 0 1 2 3 4 5 6 7")[0]


# ============================================================
# Tests for toric_syndrome
# ============================================================

def test_toric_syndrome_no_defects():
    """Check that no defects are detected in a clean state."""

    lattice = make_lattice()
    simulator = make_simulator()

    # Measure the face stabilizers.
    checks = [
        toric_pauli(lattice, "Z", face)
        for face in lattice["faces"]
    ]

    syndrome = toric_syndrome(simulator, checks, lattice)

    assert syndrome == []


def test_toric_syndrome_with_defects():
    """Check that defects are correctly identified."""

    lattice = make_lattice()
    simulator = make_simulator()

    # Apply an X error to the first physical qubit.
    simulator.do(stim.Circuit("X 0"))

    checks = [
        toric_pauli(lattice, "Z", face)
        for face in lattice["faces"]
    ]

    syndrome = toric_syndrome(simulator, checks, lattice)

    # Every face containing edge 0 should have a defect.
    expected_syndrome = [
        lattice["sites"][i]
        for i, face in enumerate(lattice["faces"])
        if 0 in face
    ]

    assert syndrome == expected_syndrome


def test_toric_syndrome_empty_checks():
    """Check that an empty list of checks returns no defects."""

    lattice = make_lattice()
    simulator = make_simulator()

    syndrome = toric_syndrome(simulator, [], lattice)

    assert syndrome == []
