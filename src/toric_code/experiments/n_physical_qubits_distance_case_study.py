import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

from toric_code.core import (shortest_loop, geometries, max_distance,
                             best_parameters)


# ============================================================
# I - DEFAULT PARAMETERS
# ============================================================

PHYSICAL_QUBITS = 1800
MAX_PHYSICAL_QUBITS = 2000

FIGURE_SIZE = (10, 4)      # inches
RESOLUTION = 150           # dots per inch

# ============================================================
# II - LOGIC
# ============================================================

# ============================================================
# II.1 Distance across every code on a fixed number of qubits
# ============================================================

def calculate_distances(physical_qubits):
    """Calculate the distance of every code built on a fixed number of qubits.

    A code on n physical qubits has n = 2 * alpha * delta, so the geometries
    are the divisor pairs of n / 2, and each of them admits delta twists.

    Parameters
    ----------
    physical_qubits : int
        Number of physical qubits n.  Must be even.

    Returns
    -------
    lattices : list of tuple
        The (alpha, delta) geometries, one per row of the grid.

    grid : numpy.ndarray
        Distances, of shape (number of geometries, largest delta).  Entry
        [row, beta] is the distance of the geometry in that row with twist
        beta.  Entries beyond a geometry's own delta are NaN, since the twist
        is only defined modulo delta.
    """

    lattices = geometries(physical_qubits)
    widest = max(delta for _, delta in lattices)

    grid = np.full((len(lattices), widest), np.nan)

    for row, (alpha, delta) in enumerate(lattices):
        for beta in range(delta):
            grid[row, beta] = shortest_loop(alpha, delta, beta)

    return lattices, grid

# ============================================================
# II.2 Largest Distance as a function of the number of qubits
# ============================================================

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
# III DISPLAY FEATURES
# ============================================================

# ============================================================
# III.1 Plot Distances
# ============================================================

def plot_distances(lattices, grid, optima, physical_qubits,
                   figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Plot the distances as a heatmap, marking the parameters that do best.

    Parameters
    ----------
    lattices : list of tuple
        The (alpha, delta) geometries, one per row of the grid.

    grid : numpy.ndarray
        Distances for each geometry and twist, as returned by
        calculate_distances.

    optima : list of tuple
        The (alpha, delta, beta) triples reaching the largest distance.

    physical_qubits : int
        Number of physical qubits n, used for the title.

    figsize : tuple of float, optional
        Width and height of the figure in inches.  Defaults to FIGURE_SIZE.

    dpi : int, optional
        Resolution in dots per inch.  Defaults to RESOLUTION.  Together with
        figsize this fixes how many pixels the figure holds, and so how far
        it can be zoomed into before the cells blur: there are delta twists
        to resolve along the horizontal axis.

    save_to : str or pathlib.Path, optional
        Where to write the figure.  A notebook caps how far an inline image
        can be enlarged, so save it and open it outside the browser to see
        the individual cells at full resolution.

    Returns
    -------
    None
        Displays the heatmap, and saves it if save_to was given.
    """

    fig, ax = plt.subplots(figsize=figsize, dpi=dpi, layout="constrained")

    mesh = ax.pcolormesh(grid, cmap="viridis")

    # Each optimum is marked at the centre of its cell: the row of its
    # geometry, the column of its twist.
    rows = {lattice: row for row, lattice in enumerate(lattices)}

    ax.scatter(
        [beta + 0.5 for _, _, beta in optima],
        [rows[(alpha, delta)] + 0.5 for alpha, delta, _ in optima],
        marker="*",
        s=90,
        color="white",
        edgecolor="black",
        linewidth=0.4,
        zorder=3,
        label=rf"largest distance $d={max_distance(physical_qubits)}$",
    )

    ax.set_yticks(
        np.arange(len(lattices)) + 0.5,
        [rf"${alpha} \times {delta}$" for alpha, delta in lattices],
        fontsize=7,
    )

    ax.xaxis.set_major_locator(MaxNLocator(integer=True))

    ax.set(
        xlabel=r"Twist parameter $\beta$",
        ylabel=r"Geometry $\alpha \times \delta$",
    )

    ax.set_title(
        f"Code distance across every geometry on {physical_qubits} physical qubits",
        fontsize=10,
        fontweight="bold",
    )

    ax.legend(
        bbox_to_anchor=(0.5, -0.6 / figsize[1]),
        loc="upper center",
        frameon=False,
    )

    fig.colorbar(mesh, label=r"Distance $d$")

    if save_to is not None:
        fig.savefig(save_to, dpi=dpi, bbox_inches="tight")

    plt.show()

# ============================================================
# III.2 Plot max distances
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
# IV. RUN THE EXPERIMENTS
# ============================================================

def run(physical_qubits=PHYSICAL_QUBITS,
        figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Calculate the distances, plot them, and report the best parameters.

    Parameters
    ----------
    physical_qubits : int, optional
        Number of physical qubits n.  Defaults to PHYSICAL_QUBITS.

    figsize : tuple of float, optional
        Width and height of the figure in inches.  Enlarge it to tell the
        twists of one geometry apart: the default is readable, but the wide
        geometries pack hundreds of cells into a few hundred pixels.

    dpi : int, optional
        Resolution in dots per inch.  Defaults to RESOLUTION.

    save_to : str or pathlib.Path, optional
        Where to write the figure, for inspecting it outside the notebook.

    Returns
    -------
    lattices : list of tuple
        The (alpha, delta) geometries, one per row of the grid.

    grid : numpy.ndarray
        The calculated distances, so the numbers behind the figure can be
        inspected or reused.

    optima : list of tuple
        The (alpha, delta, beta) triples reaching the largest distance.  The
        maximum is rarely reached by a single choice, and is often reached
        only by the degenerate alpha = 1 geometry of one single column.
    """

    lattices, grid = calculate_distances(physical_qubits)
    optima = best_parameters(physical_qubits)

    plot_distances(lattices, grid, optima, physical_qubits,
                   figsize=figsize, dpi=dpi, save_to=save_to)


def run_2(max_physical_qubits=MAX_PHYSICAL_QUBITS,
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

    Returns
    -------
    sizes : list of int
        The even numbers of physical qubits that were searched.

    distances : list of int
        The largest distance reachable on each of them.
    """

    sizes, distances = calculate_max_distances(max_physical_qubits)

    plot_max_distances(sizes, distances, figsize=figsize, dpi=dpi, save_to=save_to)

    return sizes, distances
