
from toric_code.lattice import toric_lattice, twisted_lattice


# ============================================================
# Tests for toric_lattice
# ============================================================

def test_standard_lattice_edges():
    """Check that the standard lattice has the correct number of edges."""

    L = 3
    lattice = toric_lattice(L)

    assert lattice["n"] == 2 * L * L


def test_standard_lattice_sites():
    """Check that the standard lattice has the correct number of sites."""

    L = 3
    lattice = toric_lattice(L)

    assert len(lattice["sites"]) == L * L


def test_standard_lattice_checks():
    """Check the number and size of the stabilizers in the standard lattice."""

    L = 3
    lattice = toric_lattice(L)

    assert len(lattice["stars"]) == L * L
    assert len(lattice["faces"]) == L * L

    assert all(len(star) == 4 for star in lattice["stars"])
    assert all(len(face) == 4 for face in lattice["faces"])


def test_standard_lattice_edge_indices():
    """Check that all stabilizer edge indices are within the valid range."""

    L = 3
    lattice = toric_lattice(L)

    assert all(
        0 <= edge < 2 * L**2
        for star in lattice["stars"]
        for edge in star
    )

    assert all(
        0 <= edge < 2 * L**2
        for face in lattice["faces"]
        for edge in face
    )


# ============================================================
# Tests for twisted_lattice
# ============================================================

def test_twisted_lattice_edges():
    """Check that the twisted lattice has the correct number of edges."""

    alpha = 3
    delta = 4
    beta = 2

    lattice = twisted_lattice(alpha, delta, beta)

    assert lattice["n"] == 2 * alpha * delta


def test_twisted_lattice_sites():
    """Check that the twisted lattice has the correct number of sites."""

    alpha = 3
    delta = 4
    beta = 2

    lattice = twisted_lattice(alpha, delta, beta)

    assert len(lattice["sites"]) == alpha * delta


def test_twisted_lattice_stabilizer_sizes():
    """Check the number and size of stabilizers in the twisted lattice."""

    alpha = 4
    delta = 5
    beta = 2

    lattice = twisted_lattice(alpha, delta, beta)

    assert len(lattice["stars"]) == alpha * delta
    assert len(lattice["faces"]) == alpha * delta

    assert all(len(star) == 4 for star in lattice["stars"])
    assert all(len(face) == 4 for face in lattice["faces"])


def test_twisted_lattice_edge_indices():
    """Check that all stabilizer edge indices are within the valid range."""

    alpha = 4
    delta = 5
    beta = 2

    lattice = twisted_lattice(alpha, delta, beta)

    assert all(
        0 <= edge < 2 * alpha * delta
        for star in lattice["stars"]
        for edge in star
    )

    assert all(
        0 <= edge < 2 * alpha * delta
        for face in lattice["faces"]
        for edge in face
    )


# ============================================================
# Tests for equivalence of standard and twisted lattices
# ============================================================

def test_standard_equal_twist_zero():
    """Check that a twisted lattice with zero twist equals the standard lattice."""

    L = 3

    T = toric_lattice(L)
    U = twisted_lattice(L, L, 0)

    assert T["n"] == U["n"]
    assert T["sites"] == U["sites"]
    assert T["stars"] == U["stars"]
    assert T["faces"] == U["faces"]
    assert T["Xloops"] == U["Xloops"]
    assert T["Zloops"] == U["Zloops"]
