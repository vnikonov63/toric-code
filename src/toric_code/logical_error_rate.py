import pymatching
import numpy as np
import sinter

# ============================================================
# LOGICAL ERROR RATE
# ============================================================

def logical_error_rate(
    circuit,
    max_shots=20_000,
    max_failures=None,
    batch=5_000,
    seed=123,
):
    """
    Estimate the logical error rate using sampling and decoding.

    Parameters
    ----------
    circuit : stim.Circuit
        Memory circuit to simulate.
    max_shots : int
        Maximum number of shots to sample.
    max_failures : int or None
        Maximum number of logical failures before stopping.
        If None, sampling continues until max_shots is reached.
    batch : int
        Number of shots generated per batch.
    seed : int
        Random seed for reproducibility.

    Returns
    -------
    Tuple
        Estimated logical error rate, number of errors, number of shots.
    """

    # Construct detector error model and decoder
    model = circuit.detector_error_model(decompose_errors=True)
    decoder = pymatching.Matching.from_detector_error_model(model)
    sampler = circuit.compile_detector_sampler(seed=seed)

    # Initialise sampling counters
    shots = 0
    failures = 0

    # Sample and decode in batches
    while shots < max_shots and (
        max_failures is None or failures < max_failures
    ):
        # Makes sure it takes a batch that does not surpass max_shots
        count = min(batch, max_shots - shots)
        detectors, observables = sampler.sample(
            count,
            separate_observables=True,
        )
        predictions = decoder.decode_batch(detectors)

        # Count shots with at least one logical failure
        failures += int(
            np.count_nonzero(
                np.any(predictions != observables, axis=1)
            )
        )
        shots += count

    # Calculate logical error rate
    p_L = failures / shots

    return p_L, failures, shots


# ============================================================
# LOGICAL ERROR RATE
# ============================================================

# Calculates statistical uncertainty using likelihood-ratio 
# interval. 
# It highlights probabilities whose likelihood is within a 
# factor of 1000 of the maximum likelihood.

def logical_error_interval(errors, shots):

    fit = sinter.fit_binomial(
        num_shots=shots,
        num_hits=errors,
        max_likelihood_factor=1000
    )

    return fit.low, fit.best, fit.high