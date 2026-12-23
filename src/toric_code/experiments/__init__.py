"""Experiments on the toric code, each run by calling its ``run()``.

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
    - exhaustive_logical_error_rate
    - logical_error_rate
    - max_distance_geometry_share
    - max_distance_per_geometry
    - noisy_vs_clean_checks_per_code
    - threshold_estimation
"""
