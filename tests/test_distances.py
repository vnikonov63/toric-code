from toric_code import ToricCode, shortest_loop
from toric_code.distances import calculate_distances


# ============================================================
# Tests for shortest_loop
# ============================================================

def test_distance_standard_torus():
    """Check the distance of a standard periodic torus."""

    assert shortest_loop(5, 5, 7) == 5


def test_distance_zero_twist():
    """Check the distance when there is no twist."""

    assert shortest_loop(5, 10, 0) == 5


def test_distance_twisted_torus():
    """Check the distance for a twisted torus."""

    assert shortest_loop(5, 10, 5) == 10


def test_distance_multiple_crossings():
    """Check that cycles with multiple boundary crossings are considered."""

    assert shortest_loop(5, 20, 10) == 10


def test_distance_matches_code():
    """Check that ToricCode reports the same distance as shortest_loop."""

    for alpha, delta, beta in [(5, 5, 0), (5, 10, 5), (4, 8, 4), (2, 5, 2)]:
        assert ToricCode(alpha, delta, beta).d == shortest_loop(alpha, delta, beta)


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
