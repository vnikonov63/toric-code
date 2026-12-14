
import stim
from toric_code.targets_paulis import toric_targets

# ============================================================
# MEMORY CIRCUIT
# ============================================================

def memory_circuit(lattice, p, q=0.0, rounds=1):
    """
    Construct a memory circuit for the toric code.

    Parameters
    ----------
    lattice : dict
        Dictionary containing lattice geometry, stabilizers and logical
        operators.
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

    # Initialise circuit and lattice parameters
    n = lattice["n"]
    m = len(lattice["stars"])
    circuit = stim.Circuit()

    # Prepare physical qubits in the |+> state
    circuit.append("RX", range(n))

    # Apply errors and measure star stabilizers
    for t in range(rounds):

        # Apply independent Z errors
        circuit.append("Z_ERROR", range(n), p)

        # Measure star stabilizers
        for star in lattice["stars"]:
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
    for k, star in enumerate(lattice["stars"]):
        records = [stim.target_rec(-n + edge) for edge in star]
        records.append(stim.target_rec(-n - m + k))
        circuit.append("DETECTOR", records)

    # Include logical X observables
    for logical_id, edges in enumerate(lattice["Xloops"]):
        records = [stim.target_rec(-n + edge) for edge in edges]
        circuit.append("OBSERVABLE_INCLUDE", records, logical_id)

    return circuit



