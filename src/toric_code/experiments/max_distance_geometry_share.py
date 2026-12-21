import matplotlib.pyplot as plt
from toric_code.core import (shortest_loop, geometries, best_parameters)

# ============================================================
# I - Default parameters.
# ============================================================
MAX_PHYSICAL_QUBITS = 1200

FIGURE_SIZE = (15, 6)
RESOLUTION = 200

# ============================================================
# II - Logic. What share of geometries realize the 
# largest distance?
# ============================================================
def calculate_optimum_percentages(max_physical_qubits):
    """What share of the geometries reach the largest distance, for every code size.

    The best distance is almost never reached by a single choice of
    (alpha, delta, beta): several geometries, and several twists of each, tie
    for it.  This measures how many do, as a percentage of all the choices
    that size allows, which is one twist for every divisor pair of n / 2.

    Parameters
    ----------
    max_physical_qubits : int
        Largest number of physical qubits to look at.

    Returns
    -------
    sizes : list of int
        The even numbers of physical qubits, from 2 upwards.

    percentages : list of float
        The share of all (alpha, delta, beta) on that size which reach the
        largest distance, from 0 to 100.

    distances : list of int
        That largest distance, kept so the sizes reaching the square root
        exactly can be picked out.
    """

    sizes = list(range(2, max_physical_qubits + 1, 2))

    percentages = []
    distances = []

    for n in sizes:
        winners = best_parameters(n)
        available = sum(delta for _, delta in geometries(n))

        percentages.append(100 * len(winners) / available)
        distances.append(shortest_loop(*winners[0]))

    return sizes, percentages, distances

# ============================================================
# III - Plot shares.
# ============================================================
def plot_optimum_percentages(sizes, percentages, distances, figsize=FIGURE_SIZE,
                             dpi=RESOLUTION, save_to=None):
    """Plot the share of geometries tying for the best distance, against the code size.

    The share falls away steadily: the bigger the code, the more choices there
    are and the rarer the best one is among them.  The vertical axis is
    logarithmic, since the share spans three orders of magnitude.  The sizes
    whose best distance is exactly the square root of n are marked separately.

    Parameters
    ----------
    sizes : list of int
        Numbers of physical qubits, as returned by
        calculate_optimum_percentages.

    percentages : list of float
        The share of geometries reaching the largest distance on each size.

    distances : list of int
        The largest distance on each size.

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

    ax.plot(sizes, percentages, "-", linewidth=0.7, color="0.6",
            label="every code size")

    # The sizes that reach the square root exactly, where d - 1 geometries do.
    exact = [(n, p) for n, p, d in zip(sizes, percentages, distances) if d * d == n]

    ax.plot([n for n, _ in exact], [p for _, p in exact], "o",
            markersize=4, label=r"$d = \sqrt{n}$ exactly")

    ax.set_yscale("log")

    ax.set(
        xlabel=r"Physical qubits $n = 2 \alpha \delta$",
        ylabel="Geometries reaching it (%)",
    )

    ax.set_title(
        "Share of the geometries that reach the best distance\n"
        f"out of every $(\\alpha, \\delta, \\beta)$ the size allows, for each "
        f"even $n \\leq {max(sizes)}$",
        fontsize=10,
        fontweight="bold",
    )

    ax.grid(alpha=0.2)

    ax.legend(
        bbox_to_anchor=(0.5, -0.6 / figsize[1]),
        loc="upper center",
        ncol=2,
        frameon=False,
    )

    if save_to is not None:
        fig.savefig(save_to, dpi=dpi, bbox_inches="tight")

    plt.show()

# ============================================================
# IV - Run experiment.
# ============================================================
def run(max_physical_qubits=MAX_PHYSICAL_QUBITS,
          figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Measure the share of geometries reaching the best distance, and plot it.

    Parameters
    ----------
    max_physical_qubits : int, optional
        Largest number of physical qubits to look at.  Defaults to
        MAX_PHYSICAL_QUBITS.

    figsize : tuple of float, optional
        Width and height of the figure in inches.

    dpi : int, optional
        Resolution in dots per inch.

    save_to : str or pathlib.Path, optional
        Where to write the figure.
   """

    sizes, percentages, distances = calculate_optimum_percentages(max_physical_qubits)

    plot_optimum_percentages(sizes, percentages, distances,
                             figsize=figsize, dpi=dpi, save_to=save_to)