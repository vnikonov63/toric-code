"""Kitaev toric code on a (possibly twisted) periodic square lattice.

The centre of the package is the :class:`ToricCode` class in
:mod:`toric_code.core`.  It owns the geometry: the vertices, the qubits on
the edges, the star and plaquette stabilizers, the logical loops, and the
binary check matrices built from them.  Everything else in the package takes
a ToricCode and does something with it:

    from toric_code import ToricCode, check_code, memory_circuit

    code = ToricCode(3)             # the [[18, 2, 3]] square torus
    code = ToricCode(4, 8, 4)       # 4 columns, 8 rows, twist 4
    check_code(code)                # verify the commutation relations and k

Experiments live in :mod:`toric_code.experiments`, one self-contained module
each, and are showcased in notebooks/getting_started.ipynb:

    from toric_code.experiments import distance_vs_twist
    distance_vs_twist.run()

Two parts of the package are deliberately left out of this namespace and must be
imported by hand:

    toric_code.experiments  pulls in matplotlib
    toric_code.feedback     runs a demonstration on import
"""

from toric_code.core import ToricCode, shortest_loop
from toric_code.binary import binary_matrix, rank_f2, check_code
from toric_code.circuits import memory_circuit
from toric_code.logical_error_rate import logical_error_rate
from toric_code.targets_paulis import toric_targets, toric_pauli

__all__ = [
    "ToricCode",
    "shortest_loop",
    "binary_matrix",
    "rank_f2",
    "check_code",
    "memory_circuit",
    "logical_error_rate",
    "toric_targets",
    "toric_pauli",
]
