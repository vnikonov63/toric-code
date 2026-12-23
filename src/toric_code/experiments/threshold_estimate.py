from typing import List

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter
import sinter

from toric_code.core import ToricCode, shortest_loop
from toric_code.stim_interface import memory_circuit

# ============================================================
# I - Default parameters.
# ============================================================
# Odd distances only: a d = 4 code corrects the same single error a d = 3
# one does, on more qubits, so an even member sits above its odd neighbour
# and the family stops being ordered.
DISTANCES = (3, 5, 7)
SEARCH_LIMIT = 40

PROBABILITIES = np.geomspace(0.01, 1, 99)

# Perfect checks by default: the only noise in the circuit is the data noise
# being swept.  Set it True to make the checks as noisy as the data, q = p.
NOISY_CHECKS = False

# One round, since a trusted check needs no repetition; None stores each code
# for as many rounds as its own distance, which is what noisy checks want.
ROUNDS = 1

# Above this the curves sit on their saturation plateau and the decoder is
# guessing, so a crossing there says nothing about distance.
CEILING = 0.5

MAX_SHOTS = 50_000
MAX_ERRORS = 500
WORKERS = 4

FIGURE_SIZE = (15, 6)
RESOLUTION = 200

COLOURS = ["#1F4E79", "#C2562F", "#2E7D4F", "#6A4C93", "#A03E6B"]

# ==============================================================
# II - Logic.  A twist buys distance; does it keep the threshold?
# ==============================================================
def cheapest_code(d, twisted=True, limit=SEARCH_LIMIT):
    """Smallest lattice of distance exactly d, twisted or kept square."""

    best = min(
        ((2 * alpha * delta, alpha, delta, beta)
         for alpha in range(1, limit + 1)
         for delta in range(alpha, limit + 1)
         for beta in (range(delta // 2 + 1) if twisted else (0,))
         if shortest_loop(alpha, delta, beta) == d),
        default=None,
    )

    return None if best is None else ToricCode(*best[1:])


def calculate_thresholds(distances=DISTANCES, probabilities=PROBABILITIES,
                         max_shots=MAX_SHOTS, max_errors=MAX_ERRORS,
                         workers=WORKERS, progress=False, limit=SEARCH_LIMIT,
                         noisy_checks=NOISY_CHECKS, rounds=ROUNDS):
    """Store both families over the error sweep, with the checks either
    perfect or as noisy as the data."""

    tasks = []

    for twisted, family in [(False, "square"), (True, "twisted")]:
        for d in distances:

            code = cheapest_code(d, twisted, limit)

            if code is None:
                continue

            for p in probabilities:

                tasks.append(
                    sinter.Task(
                        circuit=memory_circuit(
                            code, p, p if noisy_checks else 0.0,
                            code.d if rounds is None else rounds),
                        json_metadata={
                            'family': family,
                            'checks': "noisy" if noisy_checks else "perfect",
                            'rounds': code.d if rounds is None else rounds,
                            'alpha': code.alpha,
                            'delta': code.delta,
                            'beta': code.beta,
                            'd': code.d,
                            'n': code.n,
                            'p': float(p),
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


def threshold_band(stats, family, ceiling=CEILING):
    """First and last crossing between a smaller and a larger distance of the
    family."""

    curves = {}

    for stat in stats:
        meta = stat.json_metadata

        if meta['family'] != family or stat.shots == 0:
            continue

        # A run with no failure only bounds the rate from above; one failure
        # in its shots is the closest honest stand-in.
        curves.setdefault(meta['d'], {})[meta['p']] = max(
            stat.errors / stat.shots, 1.0 / stat.shots)

    found = []

    for small_d, small in curves.items():
        for large_d, large in curves.items():

            if small_d >= large_d:
                continue

            ps = sorted(set(small) & set(large))
            gaps = [np.log(large[p]) - np.log(small[p]) for p in ps]

            found += [
                np.exp(np.log(p0) + (np.log(p1) - np.log(p0)) * -g0 / (g1 - g0))
                for (p0, g0), (p1, g1) in zip(zip(ps, gaps),
                                              zip(ps[1:], gaps[1:]))
                if g0 < 0 <= g1 and max(small[p0], large[p0]) < ceiling
            ]

    return (float(min(found)), float(max(found))) if found else None

# ============================================================
# III - Plot one family per panel.
# ============================================================
def plot_thresholds(stats, uncertainty=False, figsize=FIGURE_SIZE,
                    dpi=RESOLUTION, save_to=None):
    """Draw both families on shared axes, one line per distance, with the
    threshold band shaded."""

    distances = sorted({stat.json_metadata['d'] for stat in stats})
    colours = {
        d: COLOURS[index % len(COLOURS)]
        for index, d in enumerate(distances)
    }

    fig, axes = plt.subplots(1, 2, figsize=figsize, dpi=dpi, sharex=True,
                             sharey=True, layout="constrained")

    panels = [
        ("square", r"Untwisted squares, $\beta = 0$"),
        ("twisted", "Cheapest twist of the same distance"),
    ]

    for ax, (family, title) in zip(axes, panels):

        sinter.plot_error_rate(
            ax=ax,
            stats=stats,
            filter_func=lambda stat, family=family: (
                stat.json_metadata['family'] == family
            ),
            x_func=lambda stat: stat.json_metadata['p'],
            group_func=lambda stat: (stat.json_metadata['d'],
                                     stat.json_metadata['n']),
            plot_args_func=lambda index, group, group_stats: {
                'color': colours[group[0]],
                'label': f"d = {group[0]}, n = {group[1]}",
                'marker': '',
                'linewidth': 1.6,
            },
            highlight_max_likelihood_factor=1000.0 if uncertainty else None,
        )

        ax.loglog()

        # Labelled ticks inside the decade, not just at its ends: the whole
        # sweep lives in two decades.
        ax.xaxis.set_major_locator(
            LogLocator(subs=(1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0)))
        ax.xaxis.set_minor_locator(LogLocator(subs=np.arange(1.0, 10.0, 0.2)))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda p, _: f"{p:g}"))
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.tick_params(axis='x', which='major', labelsize=8)

        band = threshold_band(stats, family)

        if band is not None:
            ax.axvspan(*band, color="0.35", alpha=0.10, zorder=0)

            for edge in band:
                ax.axvline(edge, color="0.35", linestyle="--", linewidth=1.0,
                           zorder=0)

            title += (f"\n threshold between $p = {band[0]:.3f}$ "
                      f"and ${band[1]:.3f}$")

        ax.set_title(title, fontsize=10, fontweight="bold")
        ax.set_xlabel("Physical Error Rate $p$")
        ax.grid(which='major', alpha=0.4)
        ax.grid(which='minor', alpha=0.15)
        ax.legend(fontsize=8)

    axes[0].set_ylabel("Logical Error Rate over the Whole Memory Experiment")

    checks = ("Noisy checks, $q = p$"
              if stats[0].json_metadata['checks'] == "noisy"
              else "Perfect checks, $q = 0$")

    repeats = {stat.json_metadata['rounds'] for stat in stats}

    stored = ("stored for d rounds" if len(repeats) != 1
              else f"stored for {repeats.pop()} rounds".replace("1 rounds",
                                                                "one round"))

    fig.suptitle(
        f"Threshold of a growing family: {checks}, {stored}",
        fontsize=11,
        fontweight="bold",
    )

    if save_to is not None:
        fig.savefig(save_to, dpi=dpi, bbox_inches="tight")

    plt.show()

# ============================================================
# IV - Run experiment.
# ============================================================
def run(distances=DISTANCES, probabilities=PROBABILITIES, max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS, workers=WORKERS, progress=False,
        uncertainty=True, figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None,
        limit=SEARCH_LIMIT, noisy_checks=NOISY_CHECKS, rounds=ROUNDS):
    """Estimate the threshold of each family and plot the result."""

    stats = calculate_thresholds(distances, probabilities, max_shots=max_shots,
                                 max_errors=max_errors, workers=workers,
                                 progress=progress, limit=limit,
                                 noisy_checks=noisy_checks, rounds=rounds)

    plot_thresholds(stats, uncertainty=uncertainty, figsize=figsize, dpi=dpi,
                    save_to=save_to)
