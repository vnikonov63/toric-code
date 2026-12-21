import numpy as np
import matplotlib.pyplot as plt

from toric_code.core import (max_distance)

# ============================================================
# I - Default parameters.
# ============================================================
MAX_PHYSICAL_QUBITS = 1200

FIGURE_SIZE = (15, 6)
RESOLUTION = 200

# =================================================================
# II - Logic.  What is the largest distance for the given number 
# of qubits?
# =================================================================
def calculate_max_distances(max_physical_qubits):
    """Calculate the largest reachable distance for every code size up to a bound.

    A code has n = 2 * alpha * delta physical qubits, so only even n exist and
    the sweep steps by two.  For each of them every geometry and every twist is
    searched, and the best distance kept.

    Parameters
    ----------
    max_physical_qubits : int
        Largest number of physical qubits to look at.

    Returns
    -------
    sizes : list of int
        The even numbers of physical qubits, from 2 upwards.

    distances : list of int
        The largest distance reachable on each of those sizes.
    """

    sizes = list(range(2, max_physical_qubits + 1, 2))
    distances = [max_distance(n) for n in sizes]

    return sizes, distances

# ============================================================
# III - Plot maximum distances.
# ============================================================
def plot_max_distances(sizes, distances, figsize=FIGURE_SIZE, dpi=RESOLUTION,
                       save_to=None):
    """Plot the largest reachable distance against the number of physical qubits.

    The square root of n is drawn alongside it: no code on n qubits has ever
    been found to beat it, and the best ones sit right on it.

    Parameters
    ----------
    sizes : list of int
        Numbers of physical qubits, as returned by calculate_max_distances.

    distances : list of int
        The largest distance reachable on each size.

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

    ax.plot(sizes, [np.sqrt(n) for n in sizes], "--",
            color="0.5", linewidth=1, label=r"$\sqrt{n}$")

    ax.plot(sizes, distances, "-", linewidth=1.2,
            label=r"largest reachable $d$")

    ax.set(
        xlabel=r"Physical qubits $n = 2 \alpha \delta$",
        ylabel=r"Distance $d$",
    )

    ax.set_title(
        "Best distance reachable on a given number of physical qubits\n"
        f"every geometry and every twist searched, for each even "
        f"$n \\leq {max(sizes)}$",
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
    """Sweep the number of physical qubits and plot the best distance each reaches.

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

    sizes, distances = calculate_max_distances(max_physical_qubits)

    plot_max_distances(sizes, distances, figsize=figsize, dpi=dpi, save_to=save_to)