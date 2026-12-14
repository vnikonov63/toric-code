from toric_code.distances import distance, calculate_distances


# ============================================================
# Tests for distance
# ============================================================

def test_distance_standard_torus():
    """Check the distance of a standard periodic torus."""

    lattice = {
        "alpha": 5,
        "delta": 5,
        "beta": 7,
    }

    assert distance(lattice) == 5


def test_distance_zero_twist():
    """Check the distance when there is no twist."""

    lattice = {
        "alpha": 5,
        "delta": 10,
        "beta": 0,
    }

    assert distance(lattice) == 5


def test_distance_twisted_torus():
    """Check the distance for a twisted torus."""

    lattice = {
        "alpha": 5,
        "delta": 10,
        "beta": 5,
    }

    assert distance(lattice) == 10


def test_distance_multiple_crossings():
    """Check that cycles with multiple boundary crossings are considered."""

    lattice = {
        "alpha": 5,
        "delta": 20,
        "beta": 10,
    }

    assert distance(lattice) == 10


def test_calculate_distances():
    """Check that distances are calculated for all geometries and twists."""

    geometries = [
        (5, 5),
        (5, 8)
    ]

    betas = [0, 5, 10, 15]

    distances = calculate_distances(geometries, betas)

    assert len(distances) == len(geometries)

    for geometry_distances in distances:
        assert len(geometry_distances) == len(betas)

    assert distances == [
        [5, 5, 5, 5],
        [5, 8, 7, 6]
    ]

# ============================================================
# Tests for distances_geometry
# ============================================================

def test_calculate_distances_geometry():
    """Check distance calculation for a single geometry."""

    geometries = [(5, 10)]
    betas = [0, 5, 10]

    distances = calculate_distances(geometries, betas)

    assert distances == [[5, 10, 5]]
