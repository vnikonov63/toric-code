import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from toric_code.core import (shortest_loop, geometries, max_distance, best_parameters)

# ============================================================
# I - Default parameters.
# ============================================================
PHYSICAL_QUBITS = 1200

FIGURE_SIZE = (15, 6)
RESOLUTION = 200

# ===========================================================
# II - Logic. What is the distance for every possible geometry 
# and twist for the given number of physical qubits?
# ===========================================================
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
# III - Plot distances.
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
        Resolution in dots per inch.  Defaults to RESOLUTION.

    save_to : str or pathlib.Path, optional
        Where to write the figure.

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
# IV - Run experiment.
# ============================================================
def run(physical_qubits=PHYSICAL_QUBITS,
        figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Calculate the distances, plot them, and report the best parameters.

    Parameters
    ----------
    physical_qubits : int, optional
        Number of physical qubits n.  Defaults to PHYSICAL_QUBITS.

    figsize : tuple of float, optional
        Width and height of the figure in inches.

    dpi : int, optional
        Resolution in dots per inch.  Defaults to RESOLUTION.

    save_to : str or pathlib.Path, optional
        Where to write the figure, for inspecting it outside the notebook. 
        A notebook caps how far an inline image can be enlarged, so save 
        it and open it outside the browser to see the individual cells 
        at full resolution.
    """

    lattices, grid = calculate_distances(physical_qubits)
    optima = best_parameters(physical_qubits)

    plot_distances(lattices, grid, optima, physical_qubits,
                   figsize=figsize, dpi=dpi, save_to=save_to)