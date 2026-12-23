"""Kitaev toric code on a (possibly twisted) periodic square lattice.

### Example
    from toric_code import ToricCode, memory_circuit

    code = ToricCode(3)             # the [[18, 2, 3]] square torus
    code = ToricCode(4, 8, 4)       # 4 columns, 8 rows, twist 4

Experiments must be imported by hand, because they pull in matplotlib:

    from toric_code.experiments import distance_vs_twist
    distance_vs_twist.run()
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
