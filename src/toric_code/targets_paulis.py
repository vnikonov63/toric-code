import stim

# ============================================================
# STIM CIRCUIT CONSTRUCTION AUX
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