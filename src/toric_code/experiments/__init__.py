"""Experiments on the toric code.

Each module here is one self-contained experiment: it owns its parameters,
computes its data, and draws its figure.  Nothing is executed on import, so an
experiment is run by calling its ``run()``:

    from toric_code.experiments import distance_vs_twist

    distance_vs_twist.run()                                  # default parameters
    distance_vs_twist.run(geometries=[(3, 9)], betas=range(5))

Experiments pull in matplotlib and are deliberately kept out of the top-level
:mod:`toric_code` namespace.  They are showcased in
``notebooks/getting_started.ipynb``.

    distance_vs_twist
        code distance as a function of the twist parameter
    n_physical_qubits_distance_case_study
        code distance across every geometry and twist on a fixed number of qubits
    error_strings
        open and closed Pauli strings, and logical errors
"""
