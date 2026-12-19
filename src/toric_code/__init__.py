"""Kitaev toric code on a (possibly twisted) periodic square lattice.

The centre of the package is the :class:`ToricCode` class in
:mod:`toric_code.core`.  It owns the geometry: the vertices, the qubits on
the edges, the star and plaquette stabilizers, the logical loops, and the
binary check matrices built from them.  Everything else in the package takes
a ToricCode and does something with it:

    from toric_code import ToricCode, memory_circuit

    code = ToricCode(3)             # the [[18, 2, 3]] square torus
    code = ToricCode(4, 8, 4)       # 4 columns, 8 rows, twist 4

Experiments live in :mod:`toric_code.experiments`, one self-contained module
each, and are showcased in notebooks/getting_started.ipynb:

    from toric_code.experiments import distance_vs_twist
    distance_vs_twist.run()

Experiments are deliberately left out of this namespace and must be imported by
hand, because they pull in matplotlib.
"""

from toric_code.core import (ToricCode, shortest_loop, geometries, max_twist_distance,
                            best_twists, max_distance, best_parameters,
                            binary_matrix, rank_f2)
from toric_code.stim_interface import memory_circuit, toric_targets, toric_pauli
from toric_code.logical_error_rate import logical_error_rate

__all__ = [
    "ToricCode",
    "shortest_loop",
    "geometries",
    "max_twist_distance",
    "best_twists",
    "max_distance",
    "best_parameters",
    "binary_matrix",
    "rank_f2",
    "memory_circuit",
    "logical_error_rate",
    "toric_targets",
    "toric_pauli",
]
