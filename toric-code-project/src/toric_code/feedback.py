
import stim
from toric_code.lattice import toric_lattice

"""

"""
# ============================================================
# Stim circuit construction
# ============================================================

def toric_targets(axis, edges):
    """Convert edge indices into Stim targets for a multi-qubit Pauli product.

    Parameters
    ----------
    axis : str
        Pauli operator, either "X" or "Z".
    edges : list of int
        Edge indices on which the Pauli operator acts.

    Returns
    -------
    list
        List of Stim targets representing the multi-qubit Pauli product.
    """

    if axis not in ("X", "Z"):
        raise ValueError("Axis must be either 'X' or 'Z'.")

    target = {"X": stim.target_x, "Z": stim.target_z}[axis]

    targets = []

    for edge in edges:
        if targets:
            targets.append(stim.target_combiner())

        targets.append(target(edge))

    return targets


def toric_pauli(lattice, axis, edges):
    """Convert an operator support into a Stim Pauli string.

    Parameters
    ----------
    lattice : dict
        Dictionary containing lattice geometry and the total number of edges.
    axis : str
        Pauli operator, either "X" or "Z".
    edges : list of int
        Edge indices on which the Pauli operator acts.

    Returns
    -------
    stim.PauliString
        Pauli string of length n, with the specified operator acting
        on the selected edges and identity operators elsewhere.
    """

    if axis not in ("X", "Z"):
        raise ValueError("Axis must be either 'X' or 'Z'.")

    pauli = stim.PauliString(lattice["n"])

    for edge in edges:
        if not 0 <= edge < lattice["n"]:
            raise ValueError(
                f"Edge index {edge} is outside the range 0 to {lattice['n'] - 1}."
            )

        pauli[edge] = axis

    return pauli


def toric_ground_circuit(lattice, initial_state):
    """Prepare a toric-code logical ground state using stabilizer measurements
    and measurement-based feedback.

    Parameters
    ----------
    lattice : dict
        Dictionary containing lattice geometry and operator supports.
    initial_state : str
        Initial physical qubit state, either "0" or "+".

    Returns
    -------
    stim.Circuit
        Circuit preparing the toric-code ground state.
    """

    if initial_state not in ("0", "+"):
        raise ValueError("Initial state must be either '0' or '+'.")

    circuit = stim.Circuit()

    if initial_state == "0":

        # Prepare all physical qubits in |0>.
        circuit.append("RZ", range(lattice["n"]))

        # Measure all X-type star stabilizers.
        for star in lattice["stars"]:
            circuit.append("MPP", toric_targets("X", star))

        n_measurements = len(lattice["stars"])

    else:

        # Prepare all physical qubits in |+>.
        circuit.append("RX", range(lattice["n"]))

        # Measure all Z-type face stabilizers.
        for face in lattice["faces"]:
            circuit.append("MPP", toric_targets("Z", face))

        n_measurements = len(lattice["faces"])

    # Apply measurement-dependent corrections to obtain the desired
    # stabilizer eigenvalues.
    for index, (i, j) in enumerate(lattice["sites"]):

        outcome = stim.target_rec(-n_measurements + index)

        if initial_state == "0":

            # Path from star (i,j) to the reference star (0,0).
            path = (
                [lattice["h"](x, j) for x in range(i)]
                + [lattice["v"](0, y) for y in range(j)]
            )

            # Apply conditional Z corrections.
            for edge in path:
                circuit.append("CZ", [outcome, edge])

        else:

            # Dual path from face (i,j) to the reference face (0,0).
            path = (
                [lattice["v"](x, j) for x in range(1, i + 1)]
                + [lattice["h"](0, y) for y in range(1, j + 1)]
            )

            # Apply conditional X corrections.
            for edge in path:
                circuit.append("CX", [outcome, edge])

    return circuit


# ============================================================
# Syndrome extraction
# ============================================================

def toric_syndrome(simulator, checks, lattice):
    """Identify the positions of defects in the toric-code lattice.

    Parameters
    ----------
    simulator : stim.TableauSimulator
        Simulator containing the quantum state.
    checks : list
        Stabilizer observables to be measured.
    lattice : dict
        Dictionary containing the lattice geometry.

    Returns
    -------
    list of tuple
        Positions of stabilizers with eigenvalue -1.
    """

    return [
        site
        for site, check in zip(lattice["sites"], checks)
        if simulator.peek_observable_expectation(check) == -1
    ]


# ============================================================
# Stabilizer and logical operators
# ============================================================

U = toric_lattice(3)

toric_A_u = [
    toric_pauli(U, "X", edges)
    for edges in U["stars"]
]

toric_B_u = [
    toric_pauli(U, "Z", edges)
    for edges in U["faces"]
]

toric_X_u = [
    toric_pauli(U, "X", edges)
    for edges in U["Xloops"]
]

toric_Z_u = [
    toric_pauli(U, "Z", edges)
    for edges in U["Zloops"]
]


# ============================================================
# Ground-state preparation
# ============================================================

toric_ground_u = stim.TableauSimulator(seed=123)
toric_ground_u.do(toric_ground_circuit(U, "0"))


# ============================================================
# Open Pauli string
# ============================================================

toric_damaged_open_u = toric_ground_u.copy()

# Apply X errors along an open string.
toric_damaged_open_u.do(stim.Circuit("X 9 15"))

X_edges_open_u = [
    U["v"](0, 0),
    U["v"](2, 0)
]

# Extract the syndrome.
syndrome_open_u = toric_syndrome(
    toric_damaged_open_u, toric_B_u, U
)

print("X-error edges for open string:", X_edges_open_u)
print("Magnetic flux positions:", syndrome_open_u)
print()

print(
    "We apply a correction in two ways: following the original "
    "error path and using a shorter path."
)

# Recovery following the original error path.
toric_correct_u = toric_damaged_open_u.copy()
toric_correct_u.do(stim.Circuit("X 9 15"))

# Recovery using a shorter path.
toric_wrong_u = toric_damaged_open_u.copy()
toric_wrong_u.do(stim.Circuit("X 12"))

# Compare the recovery operations.
for label, simulator in [
    ("actual path", toric_correct_u),
    ("shorter path", toric_wrong_u)
]:

    checks_ok = all(
        simulator.peek_observable_expectation(check) == 1
        for check in toric_A_u + toric_B_u
    )

    logical_z = [
        simulator.peek_observable_expectation(operator)
        for operator in toric_Z_u
    ]

    print(
        f"Recovery by {label:12}: "
        f"all checks +1 = {checks_ok}, "
        f"<Z_L> = {logical_z}"
    )


# ============================================================
# Closed Pauli string
# ============================================================

toric_damaged_closed_u = toric_ground_u.copy()

# Apply X errors along a closed string.
toric_damaged_closed_u.do(stim.Circuit("X 9 12 15"))

X_edges_closed_u = [
    U["v"](0, 0),
    U["v"](1, 0),
    U["v"](2, 0)
]

# Extract the syndrome.
syndrome_closed_u = toric_syndrome(
    toric_damaged_closed_u, toric_B_u, U
)

# Evaluate the logical Z operators.
logical_z = [
    toric_damaged_closed_u.peek_observable_expectation(operator)
    for operator in toric_Z_u
]

print()
print("X-error edges for closed string:", X_edges_closed_u)
print("Magnetic flux positions:", syndrome_closed_u)
print("No correction is applied.")
print("<Z_L> =", logical_z)
