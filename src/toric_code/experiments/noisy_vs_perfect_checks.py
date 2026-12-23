from typing import List

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter
import sinter

from toric_code.core import ToricCode, geometries
from toric_code.stim_interface import memory_circuit

# ============================================================
# I - Default parameters.
# ============================================================
QUBIT_BUDGET = 72
DISTANCES = (3, 5)

PROBABILITIES = np.geomspace(0.01, 0.1, 5)

MAX_SHOTS = 200_000
MAX_ERRORS = 1_000
WORKERS = 4

FIGURE_SIZE = (15, 6)
RESOLUTION = 200

COLOURS = ["#1F4E79", "#C2562F", "#2E7D4F", "#6A4C93"]

# There are (n, k, d). WE can provide the exact specification.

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
                                workers=WORKERS, progress=False, codes=None):
    """Store every lattice for d rounds, once with perfect checks and once with
    q = p.

    Pass codes, as ToricCode objects or (alpha, delta, beta) triples, to run
    a chosen handful of lattices instead of the enumeration; the budget and
    the distance filter then say nothing.
    """

    if codes is None:
        codes = enumerate_codes(qubit_budget, distances)
    else:
        codes = [c if isinstance(c, ToricCode) else ToricCode(*c) for c in codes]

    tasks = []

    for code in codes:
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

def threshold_band(stats, checks):
    """First and last crossing between the two distances, over all lattices.

    One lattice against another gives one threshold; a family of them gives a
    spread, because two lattices of the same distance do not fail alike.  A
    crossing is where the gap log(large) - log(small) turns from negative to
    positive: the larger distance has stopped paying.  Returns None if
    nothing crosses.
    """

    curves = {}

    for stat in stats:
        meta = stat.json_metadata

        if meta['checks'] != checks or stat.shots == 0:
            continue

        lattice = (meta['d'], meta['alpha'], meta['delta'], meta['beta'])

        # A run with no failure only bounds the rate from above; one failure
        # in its shots is the closest honest stand-in.
        curves.setdefault(lattice, {})[meta['p']] = max(
            stat.errors / stat.shots, 1.0 / stat.shots)

    distances = sorted({lattice[0] for lattice in curves})

    if len(distances) < 2:
        return None

    smalls = [c for key, c in curves.items() if key[0] == distances[0]]
    larges = [c for key, c in curves.items() if key[0] == distances[-1]]

    found = []

    for small in smalls:
        for large in larges:

            ps = sorted(set(small) & set(large))
            gaps = [np.log(large[p]) - np.log(small[p]) for p in ps]

            found += [
                np.exp(np.log(p0) + (np.log(p1) - np.log(p0)) * -g0 / (g1 - g0))
                for (p0, g0), (p1, g1) in zip(zip(ps, gaps),
                                              zip(ps[1:], gaps[1:]))
                if g0 < 0 <= g1
            ]

    return (float(min(found)), float(max(found))) if found else None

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

        # Labelled ticks inside the decade, not just at its ends: the whole
        # sweep lives in two decades.  The 7 and the 9 are left out, they
        # only crowd their neighbours.
        ax.xaxis.set_major_locator(
            LogLocator(subs=(1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0)))
        ax.xaxis.set_minor_locator(LogLocator(subs=np.arange(1.0, 10.0, 0.2)))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda p, _: f"{p:g}"))
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.tick_params(axis='x', which='major', labelsize=8)

        band = threshold_band(stats, checks)

        if band is not None:
            ax.axvspan(*band, color="0.35", alpha=0.10, zorder=0)

            for edge in band:
                ax.axvline(edge, color="0.35", linestyle="--", linewidth=1.0,
                           zorder=0)

            title += f"\n threshold between $p = {band[0]:.3f}$ and ${band[1]:.3f}$"

        ax.set_title(title, fontsize=10, fontweight="bold")
        ax.set_xlabel("Physical Error Rate $p$")
        ax.grid(which='major', alpha=0.4)
        ax.grid(which='minor', alpha=0.15)

    axes[0].set_ylabel("Logical Error Rate over the Whole Memory Experiment")

    # A chosen list of lattices need not share a qubit count; the enumeration
    # always does, and then it is worth naming.
    lattices = {
        (stat.json_metadata['alpha'], stat.json_metadata['delta'],
         stat.json_metadata['beta'])
        for stat in stats
    }

    qubits = {2 * alpha * delta for alpha, delta, _ in lattices}

    spent = (f"{len(lattices)} lattices on {qubits.pop()} qubits"
             if len(qubits) == 1 else f"{len(lattices)} chosen lattices")

    fig.suptitle(
        f"Repeated syndrome extraction: {spent}, stored for d rounds",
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
        uncertainty=True, figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None,
        codes=None):
    """Sweep the error rate for both check models and plot the result.

    codes names the lattices to run, as ToricCode objects or
    (alpha, delta, beta) triples; left out, every lattice on the qubit budget
    with one of the wanted distances is run.
    """

    stats = calculate_measurement_noise(
        qubit_budget, distances, probabilities, max_shots=max_shots,
        max_errors=max_errors, workers=workers, progress=progress,
        codes=codes)

    plot_measurement_noise(stats, uncertainty=uncertainty, figsize=figsize,
                           dpi=dpi, save_to=save_to)
