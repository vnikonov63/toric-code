import stim

# ============================================================
# STIM CIRCUIT CONSTRUCTION AUXILIARY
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


def toric_pauli(code, axis, edges):
    """Convert an operator support into a Stim Pauli string.

    Parameters
    ----------
    code : ToricCode
        The code providing the total number of qubits.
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

    pauli = stim.PauliString(code.n)

    for edge in edges:
        if not 0 <= edge < code.n:
            raise ValueError(
                f"Edge index {edge} is outside the range 0 to {code.n - 1}."
            )

        pauli[edge] = axis

    return pauli


# ============================================================
# MEMORY CIRCUIT
# ============================================================

def memory_circuit(code, p, q=0.0, rounds=1):
    """
    Construct a memory circuit for the toric code.

    Parameters
    ----------
    code : ToricCode
        The code providing the stabilizers and logical operators.
    p : float
        Probability of a physical Z error.
    q : float
        Probability of a stabilizer measurement error.
    rounds : int
        Number of stabilizer measurement rounds.

    Returns
    -------
    stim.Circuit
        Constructed memory circuit.
    """

    # Initialise circuit and code parameters
    n = code.n
    m = len(code.star_checks)
    circuit = stim.Circuit()

    # Prepare physical qubits in the |+> state
    circuit.append("RX", range(n))

    # Apply errors and measure star stabilizers
    for t in range(rounds):

        # Apply independent Z errors
        circuit.append("Z_ERROR", range(n), p)

        # Measure star stabilizers
        for star in code.star_checks:
            circuit.append("MPP", toric_targets("X", star), q)

        # Add detectors for changes in stabilizer outcomes
        for k in range(m):
            records = [stim.target_rec(-m + k)]

            # Compare with the previous measurement round
            if t > 0:
                records.append(stim.target_rec(-2 * m + k))

            circuit.append("DETECTOR", records)

    # Measure physical qubits in the X basis
    circuit.append("MX", range(n))

    # Add detectors comparing final measurements with the last
    # stabilizer measurement round
    for k, star in enumerate(code.star_checks):
        records = [stim.target_rec(-n + edge) for edge in star]
        records.append(stim.target_rec(-n - m + k))
        circuit.append("DETECTOR", records)

    # Include logical X observables
    for logical_id, edges in enumerate(code.Xloops):
        records = [stim.target_rec(-n + edge) for edge in edges]
        circuit.append("OBSERVABLE_INCLUDE", records, logical_id)

    return circuit


# ============================================================
# GROUND STATE CIRCUIT WITH FEEDBACK
# ============================================================

def toric_ground_circuit(code, initial_state):
    """Prepare a toric-code logical ground state using stabilizer measurements
    and measurement-based feedback.

    Parameters
    ----------
    code : ToricCode
        The code providing the lattice geometry and operator supports.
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
        circuit.append("RZ", range(code.n))

        # Measure all X-type star stabilizers.
        for star in code.star_checks:
            circuit.append("MPP", toric_targets("X", star))

        n_measurements = len(code.star_checks)

    else:

        # Prepare all physical qubits in |+>.
        circuit.append("RX", range(code.n))

        # Measure all Z-type plaquette stabilizers.
        for plaquette in code.plaquette_checks:
            circuit.append("MPP", toric_targets("Z", plaquette))

        n_measurements = len(code.plaquette_checks)

    # Apply measurement-dependent corrections to obtain the desired
    # stabilizer eigenvalues.
    for index, (i, j) in enumerate(code.vertices):

        outcome = stim.target_rec(-n_measurements + index)

        if initial_state == "0":

            # Path from star (i,j) to the reference star (0,0).
            path = (
                [code.h(x, j) for x in range(i)]
                + [code.v(0, y) for y in range(j)]
            )

            # Apply conditional Z corrections.
            for edge in path:
                circuit.append("CZ", [outcome, edge])

        else:

            # Dual path from plaquette (i,j) to the reference plaquette (0,0).
            path = (
                [code.v(x, j) for x in range(1, i + 1)]
                + [code.h(0, y) for y in range(1, j + 1)]
            )

            # Apply conditional X corrections.
            for edge in path:
                circuit.append("CX", [outcome, edge])

    return circuit


# ============================================================
# SYNDROME EXTRACTION
# ============================================================

def toric_syndrome(simulator, checks, code):
    """Identify the positions of defects in the toric-code lattice.

    Parameters
    ----------
    simulator : stim.TableauSimulator
        Simulator containing the quantum state.
    checks : list
        Stabilizer observables to be measured.
    code : ToricCode
        The code providing the lattice geometry.

    Returns
    -------
    list of tuple
        Positions of stabilizers with eigenvalue -1.
    """

    return [
        vertex
        for vertex, check in zip(code.vertices, checks)
        if simulator.peek_observable_expectation(check) == -1
    ]
