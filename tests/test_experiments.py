from toric_code.experiments import distance_vs_twist
from toric_code.experiments.distance_vs_twist import calculate_distances


# ============================================================
# Tests for calculate_distances
# ============================================================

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


def test_calculate_distances_geometry():
    """Check distance calculation for a single geometry."""

    geometries = [(5, 10)]
    betas = [0, 5, 10]

    distances = calculate_distances(geometries, betas)

    assert distances == [[5, 10, 5]]


# ============================================================
# Tests for run
# ============================================================

def test_run_returns_distances(monkeypatch):
    """Check that run calculates the distances and draws them once."""

    calls = []
    monkeypatch.setattr(distance_vs_twist.plt, "show", lambda: calls.append("show"))

    distances = distance_vs_twist.run(geometries=[(5, 10)], betas=[0, 5, 10])

    assert distances == [[5, 10, 5]]
    assert calls == ["show"]


def test_run_defaults(monkeypatch):
    """Check that run works with the experiment's default parameters."""

    monkeypatch.setattr(distance_vs_twist.plt, "show", lambda: None)

    distances = distance_vs_twist.run()

    assert len(distances) == len(distance_vs_twist.GEOMETRIES)

    for geometry_distances in distances:
        assert len(geometry_distances) == len(distance_vs_twist.BETAS)
