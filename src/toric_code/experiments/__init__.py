"""Experiments on the toric code.

Each module here is one self-contained experiment: it owns its parameters,
computes its data, and draws its figure.  Nothing is executed on import, so an
experiment is run by calling its ``run()``. Every experiment produces a figure 
of its own, using `matplotlib` internally. 

### Example
``
    from toric_code.experiments import distance_vs_twist

    distance_vs_twist.run() # default parameters
    distance_vs_twist.run(geometries=[(3, 9)], betas=range(5)) # custom parameters
``

### List of experiments
    - distance_vs_twist
    - error_strings
    - exhaustive_distance_list
    - logical_error_rate
    - max_distance_geometry_share
    - max_distance_per_geometry
    - noisy_vs_perfect_checks
    - threshold_estimation
"""
