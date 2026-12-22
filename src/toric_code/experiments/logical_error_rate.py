from typing import List

import numpy as np
import matplotlib.pyplot as plt
import sinter

from toric_code import ToricCode
from toric_code.core import shortest_loop
from toric_code.stim_interface import memory_circuit

# ============================================================
# I - Default parameters.
# ============================================================
PROBABILITIES = np.linspace(0, 0.3, 9)
ALPHAS = [4, 6, 8, 10]

MAX_SHOTS = 100_000
MAX_ERRORS = 500
WORKERS = 4

FIGURE_SIZE = (15, 6)
RESOLUTION = 200

# ==============================================================
# II - Logic.  How often does a memory round fail, as the
# physical error rate and the code distance change?
# ==============================================================
def calculate_logical_error_rates(probabilities=PROBABILITIES, alphas=ALPHAS,
                                  max_shots=MAX_SHOTS, max_errors=MAX_ERRORS,
                                  workers=WORKERS, progress=False):
    """Sample and decode a memory circuit over a grid of codes and error rates.

    Every (lattice, error rate) pair is handed to sinter as one task, and
    sinter runs them across several processes at once.  Each task stops early
    once it has seen max_errors failures, so the cheap points in the middle of
    the sweep do not cost the full max_shots: at a high physical error rate
    500 failures arrive long before 100,000 shots do.

    The code distance travels with each task as metadata, which is what the
    plot groups its lines by.

    Parameters
    ----------
    probabilities : array of float, optional
        Data depolarization probabilities to sweep.  Defaults to PROBABILITIES.

    alphas : list of int, optional
        Side lengths of the square lattices to compare.  Defaults to ALPHAS.

    max_shots : int, optional
        Most shots to sample at any one point.  Defaults to MAX_SHOTS.

    max_errors : int, optional
        Failures after which a point stops early.  Defaults to MAX_ERRORS.

    workers : int, optional
        Processes sinter samples with.  Defaults to WORKERS.

    progress : bool, optional
        Print sinter's progress as the tasks finish.

    Returns
    -------
    list of sinter.TaskStats
        One entry per task, carrying its shot and error counts along with the
        distance, alpha and probability it was run at.
    """

    tasks = []

    for a in alphas:

        lattice = ToricCode(a)
        d = shortest_loop(a, a, 0)

        for p in probabilities:

            tasks.append(
                sinter.Task(
                    circuit=memory_circuit(lattice, p),
                    json_metadata={
                        'd': d,
                        'alpha': a,
                        'p': p,
                    },
                )
            )

    collected_stats: List[sinter.TaskStats] = sinter.collect(
        num_workers=workers,
        tasks=tasks,
        decoders=['pymatching'],
        max_shots=max_shots,
        max_errors=max_errors,
        print_progress=progress,
    )

    return collected_stats

# ============================================================
# III - Plot the logical error rates.
# ============================================================
def plot_logical_error_rates(stats, figsize=FIGURE_SIZE, dpi=RESOLUTION,
                             save_to=None):
    """Plot the logical error rate against the physical one, one line per distance.

    sinter draws the lines, and with them the uncertainty on every point: the
    shots behind each one are its own, so the bars are not all the same width.
    A point that saw no failure at all is drawn as an arrow pointing down,
    because all the run established is an upper bound.

    Parameters
    ----------
    stats : list of sinter.TaskStats
        The collected statistics, as returned by calculate_logical_error_rates.

    figsize : tuple of float, optional
        Width and height of the figure in inches.  Defaults to FIGURE_SIZE.

    dpi : int, optional
        Resolution in dots per inch.  Defaults to RESOLUTION.

    save_to : str or pathlib.Path, optional
        Where to write the figure.

    Returns
    -------
    None
        Displays the plot, and saves it if save_to was given.
    """

    fig, ax = plt.subplots(figsize=figsize, dpi=dpi, layout="constrained")

    sinter.plot_error_rate(
        ax=ax,
        stats=stats,
        x_func=lambda stats: stats.json_metadata['p'],
        group_func=lambda stats: stats.json_metadata['d'],
    )

    ax.loglog()

    ax.set_title(
        "Toric Code Error Rates (Phenomenological Noise)",
        fontsize=10,
        fontweight="bold",
    )

    ax.set_xlabel("Physical Error Rate")
    ax.set_ylabel("Logical Error Rate per Shot")

    ax.grid(which='major')
    ax.grid(which='minor')

    ax.legend()

    if save_to is not None:
        fig.savefig(save_to, dpi=dpi, bbox_inches="tight")

    plt.show()

# ============================================================
# IV - Run experiment.
# ============================================================
def run(probabilities=PROBABILITIES, alphas=ALPHAS, max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS, workers=WORKERS, progress=False,
        figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Sweep the physical error rate for several code sizes, and plot the result.

    This is the slowest experiment in the package, but much less slow than the
    shot counts suggest: the points that would cost the most stop early.

    Parameters
    ----------
    probabilities : array of float, optional
        Data depolarization probabilities to sweep.

    alphas : list of int, optional
        Side lengths of the square lattices to compare.

    max_shots : int, optional
        Most shots to sample at any one point.

    max_errors : int, optional
        Failures after which a point stops early.

    workers : int, optional
        Processes sinter samples with.

    progress : bool, optional
        Print sinter's progress as the tasks finish.

    figsize : tuple of float, optional
        Width and height of the figure in inches.

    dpi : int, optional
        Resolution in dots per inch.

    save_to : str or pathlib.Path, optional
        Where to write the figure.
    """

    stats = calculate_logical_error_rates(
        probabilities, alphas, max_shots=max_shots, max_errors=max_errors,
        workers=workers, progress=progress)

    plot_logical_error_rates(stats, figsize=figsize, dpi=dpi, save_to=save_to)
