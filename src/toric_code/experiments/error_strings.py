import stim

from toric_code.core import ToricCode
from toric_code.stim_interface import toric_pauli, toric_ground_circuit, toric_syndrome

# ============================================================
# I - Default parameters.
# ============================================================

# ============================================================
# II - Logic. 
# ============================================================

# ============================================================
# III - Plot maximum distances.
# ============================================================

# ============================================================
# IV - Run experiment.
# ============================================================

# ============================================================
# STABILIZER AND LOGICAL OPERATORS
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

print()
print("X-error edges for closed string:", X_edges_closed_u)
print("Magnetic flux positions:", syndrome_closed_u)
print("No correction is applied.")
print("<Z_L> =", logical_z)
