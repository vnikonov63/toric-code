from typing import List

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import sinter

from toric_code.core import ToricCode, geometries
from toric_code.stim_interface import memory_circuit

# ============================================================
# I - Default parameters.
# ============================================================
QUBIT_BUDGET = 72
DISTANCES = (3, 5)

PROBABILITIES = np.geomspace(0.01, 0.16, 15)

MAX_SHOTS = 200_000
MAX_ERRORS = 1_000
WORKERS = 4

FIGURE_SIZE = (14, 6)
RESOLUTION = 200

COLOURS = ["#1F4E79", "#C2562F", "#2E7D4F", "#6A4C93"]

# ==============================================================
# II - Logic.  What does it cost to stop trusting the checks?
# ==============================================================
def enumerate_codes(qubit_budget=QUBIT_BUDGET, distances=DISTANCES):
    """Every lattice on a fixed number of qubits, keeping only the given
    distances."""

    wanted = None if distances is None else set(distances)

    codes = []

    for alpha, delta in geometries(qubit_budget):
        for beta in range(delta // 2 + 1):

            try:
                code = ToricCode(alpha, delta, beta)
            except ValueError:
                continue                        # distance 1: not a code

            if wanted is None or code.d in wanted:
                codes.append(code)

    return codes


def calculate_measurement_noise(qubit_budget=QUBIT_BUDGET,
                                distances=DISTANCES,
                                probabilities=PROBABILITIES,
                                max_shots=MAX_SHOTS, max_errors=MAX_ERRORS,
                                workers=WORKERS, progress=False):
    """Store every lattice for d rounds, once with perfect checks and once with
    q = p."""

    tasks = []

    for code in enumerate_codes(qubit_budget, distances):
        for p in probabilities:

            # Perfect checks and noisy checks, over the same d rounds.
            for q, checks in [(0.0, "perfect"), (p, "noisy")]:

                tasks.append(
                    sinter.Task(
                        circuit=memory_circuit(code, p, q, code.d),
                        json_metadata={
                            'alpha': code.alpha,
                            'delta': code.delta,
                            'beta': code.beta,
                            'd': code.d,
                            'rounds': code.d,
                            'p': float(p),
                            'checks': checks,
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
# III - Plot the two check models side by side.
# ============================================================
def plot_measurement_noise(stats, uncertainty=False, figsize=FIGURE_SIZE,
                           dpi=RESOLUTION, save_to=None):
    """Draw both check models on shared axes, one line per lattice, coloured by
    distance."""

    distances = sorted({stat.json_metadata['d'] for stat in stats})
    colours = {
        d: COLOURS[index % len(COLOURS)]
        for index, d in enumerate(distances)
    }

    fig, axes = plt.subplots(1, 2, figsize=figsize, dpi=dpi, sharex=True,
                             sharey=True, layout="constrained")

    panels = [
        ("perfect", "Perfect checks, $q = 0$"),
        ("noisy", "Noisy checks, $q = p$"),
    ]

    for ax, (checks, title) in zip(axes, panels):

        sinter.plot_error_rate(
            ax=ax,
            stats=stats,
            filter_func=lambda stat, checks=checks: (
                stat.json_metadata['checks'] == checks
            ),
            x_func=lambda stat: stat.json_metadata['p'],
            group_func=lambda stat: (
                stat.json_metadata['d'],
                stat.json_metadata['alpha'],
                stat.json_metadata['delta'],
                stat.json_metadata['beta'],
            ),
            plot_args_func=lambda index, group, group_stats: {
                'color': colours[group[0]],
                'marker': '',           # sinter varies the marker per curve;
                'alpha': 0.75,          # with ten lattices that is noise, so
                'linewidth': 1.4,       # colour alone carries the distance
            },
            highlight_max_likelihood_factor=1000.0 if uncertainty else None,
        )

        ax.loglog()
        ax.set_title(title, fontsize=10, fontweight="bold")
        ax.set_xlabel("Physical Error Rate $p$")
        ax.grid(which='major', alpha=0.4)
        ax.grid(which='minor', alpha=0.15)

    axes[0].set_ylabel("Logical Error Rate over the Whole Memory Experiment")

    qubits = 2 * stats[0].json_metadata['alpha'] * stats[0].json_metadata['delta']

    fig.suptitle(
        f"Repeated syndrome extraction: every lattice on {qubits} qubits, "
        f"stored for d rounds",
        fontsize=11,
        fontweight="bold",
    )

    fig.legend(
        handles=[
            Line2D([], [], color=colours[d], marker='o', markersize=4,
                   label=f"d = {d}")
            for d in distances
        ],
        loc="outside right upper",
        title="Distance",
        fontsize=9,
    )

    if save_to is not None:
        fig.savefig(save_to, dpi=dpi, bbox_inches="tight")

    plt.show()

# ============================================================
# IV - Run experiment.
# ============================================================
def run(qubit_budget=QUBIT_BUDGET, distances=DISTANCES,
        probabilities=PROBABILITIES, max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS, workers=WORKERS, progress=False,
        uncertainty=True, figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Sweep the error rate for both check models and plot the result"""

    stats = calculate_measurement_noise(
        qubit_budget, distances, probabilities, max_shots=max_shots,
        max_errors=max_errors, workers=workers, progress=progress)

    plot_measurement_noise(stats, uncertainty=uncertainty, figsize=figsize,
                           dpi=dpi, save_to=save_to)
