import stim

from toric_code.core import ToricCode
from toric_code.stim_interface import toric_pauli, toric_ground_circuit, toric_syndrome

# ==============================================================
# II - Logic.  What does an open string do that a closed one
# does not, and when does a correction become a logical error?
# ==============================================================
def calculate_error_strings():
    """Apply an open and a closed X string, and read off what each one does.

    The open string is corrected twice over: once along the path the error
    actually took, and once along the shorter path that closes the loop the
    other way around the torus.  Both restore every stabilizer; only one
    leaves the logical operators alone.  The closed string is left
    uncorrected, because there is nothing in its syndrome to correct.

    Returns
    -------
    code : ToricCode
        The lattice everything is measured on.

    open_string : dict
        ``edges``, the qubits the X errors sit on; ``syndrome``, the
        positions of the magnetic fluxes; and ``recoveries``, a list of
        ``(label, checks_ok, logical_z)`` for each correction tried.

    closed_string : dict
        ``edges`` and ``syndrome`` as above, and ``logical_z``, the
        expectation of each logical Z with no correction applied.
    """

    # ============================================================
    # Stabilizer and logical operators
    # ============================================================

    U = ToricCode(3)

    toric_A_u = [
        toric_pauli(U, "X", edges)
        for edges in U.star_checks
    ]

    toric_B_u = [
        toric_pauli(U, "Z", edges)
        for edges in U.plaquette_checks
    ]

    toric_X_u = [
        toric_pauli(U, "X", edges)
        for edges in U.Xloops
    ]

    toric_Z_u = [
        toric_pauli(U, "Z", edges)
        for edges in U.Zloops
    ]

    toric_ground_u = stim.TableauSimulator(seed=123)
    toric_ground_u.do(toric_ground_circuit(U, "0"))

    # ============================================================
    # Open Pauli string
    # ============================================================

    toric_damaged_open_u = toric_ground_u.copy()

    # Apply X errors along an open string.
    toric_damaged_open_u.do(stim.Circuit("X 9 15"))

    X_edges_open_u = [
        U.v(0, 0),
        U.v(2, 0)
    ]

    # Extract the syndrome.
    syndrome_open_u = toric_syndrome(
        toric_damaged_open_u, toric_B_u, U
    )

    # Recovery following the original error path.
    toric_correct_u = toric_damaged_open_u.copy()
    toric_correct_u.do(stim.Circuit("X 9 15"))

    # Recovery using a shorter path.
    toric_wrong_u = toric_damaged_open_u.copy()
    toric_wrong_u.do(stim.Circuit("X 12"))

    # Compare the recovery operations.
    recoveries = []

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

        recoveries.append((label, checks_ok, logical_z))

    # ============================================================
    # Closed Pauli string
    # ============================================================

    toric_damaged_closed_u = toric_ground_u.copy()

    # Apply X errors along a closed string.
    toric_damaged_closed_u.do(stim.Circuit("X 9 12 15"))

    X_edges_closed_u = [
        U.v(0, 0),
        U.v(1, 0),
        U.v(2, 0)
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

    open_string = {
        "edges": X_edges_open_u,
        "syndrome": syndrome_open_u,
        "recoveries": recoveries,
    }

    closed_string = {
        "edges": X_edges_closed_u,
        "syndrome": syndrome_closed_u,
        "logical_z": logical_z,
    }

    return U, open_string, closed_string

# ============================================================
# IV - Run experiment.
# ============================================================
def run():
    """Apply an open and a closed X string and report what each one did.
    """

    code, open_string, closed_string = calculate_error_strings()

    print("X-error edges for open string:", open_string["edges"])
    print("Magnetic flux positions:", open_string["syndrome"])
    print()

    print(
        "We apply a correction in two ways: following the original "
        "error path and using a shorter path."
    )

    for label, checks_ok, logical_z in open_string["recoveries"]:
        print(
            f"Recovery by {label:12}: "
            f"all checks +1 = {checks_ok}, "
            f"<Z_L> = {logical_z}"
        )

    print()
    print("X-error edges for closed string:", closed_string["edges"])
    print("Magnetic flux positions:", closed_string["syndrome"])
    print("No correction is applied.")
    print("<Z_L> =", closed_string["logical_z"])

    return code, open_string, closed_string
