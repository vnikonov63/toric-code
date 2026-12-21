import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from toric_code.core import shortest_loop

# ============================================================
# I - Default parameters.
# ============================================================
BETAS = range(10)

GEOMETRIES = [
    (4, 4),
    (1, 6),
    (1, 7),
    (1, 8),
    (1, 9),
]

FIGURE_SIZE = (15, 6)
RESOLUTION = 200

# =============================================================
# II - Logic. What is the distance for every possible twist and
# selected geometries?
# =============================================================
def calculate_distances(geometries, betas):
    """Calculate the shortest cycle length for each geometry and twist.

        Parameters
    ----------
    geometries : list of tuple
        List of lattice geometries, where each tuple contains:
            alpha : int
                Horizontal lattice dimension.
            delta : int
                Vertical lattice dimension.

    betas : list of int
        Twist parameters for which the distances are calculated.

    Returns
    -------
    list of list of int
        Distance values for each geometry.
        Each inner list contains the distances corresponding
        to the twist parameters in betas.
    """

    distances = []

    for alpha, delta in geometries:
        geometry_distances = []

        for beta in betas:
            geometry_distances.append(shortest_loop(alpha, delta, beta))

        distances.append(geometry_distances)

    return distances


# ============================================================
# III - Plot distances.
# ============================================================
def plot_distances(geometries, betas, distances, 
                   figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Plot the shortest cycle length for different lattice geometries.
    
    Parameters
    ----------
    geometries : list of tuple
        List of lattice geometries, where each tuple contains:
            alpha : int
                Horizontal lattice dimension.
            delta : int
                Vertical lattice dimension.

    betas : list of int
        Twist parameters used in the calculation.

    distances : list of list of int
        Calculated distances for each geometry and twist parameter.

    figsize : tuple of float, optional
        Width and height of the figure in inches.  Defaults to FIGURE_SIZE.

    dpi : int, optional
        Resolution in dots per inch.  Defaults to RESOLUTION.

    save_to : str or pathlib.Path, optional
        Where to write the figure.

    Returns
    -------
    None
        Displays a plot comparing the distances for the different
        lattice geometries.
    """

    fig, ax = plt.subplots(figsize=figsize, dpi=dpi, layout="constrained")


    for _, ((alpha, delta), geometry_distances) in enumerate(
        zip(geometries, distances)
    ):
        label = (
            rf"$\alpha={alpha}$  $\delta={delta}$"
        )

        ax.plot(
            betas,
            geometry_distances,
            "-o",
            label=label,
        )

    ax.xaxis.set_major_locator(MultipleLocator(1))
    ax.yaxis.set_major_locator(MultipleLocator(1))
    
    ax.set(
    xlabel=r"Twist parameter $\beta$",
    ylabel=r"Distance $d$",
    )

    ax.set_title(
    "Code distance for different lattice geometries",
    fontsize=10,
    fontweight="bold",
    )

    ax.grid(alpha=0.2)

    ax.legend(
        bbox_to_anchor=(0.5, -0.15),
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
def run(geometries=GEOMETRIES, 
        betas=BETAS, figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Calculate the distances and plot them.

    Parameters
    ----------
    geometries : list of tuple, optional
        Lattice geometries (alpha, delta) to compare.  Defaults to GEOMETRIES.

    betas : list of int, optional
        Twist parameters to sweep.  Defaults to BETAS.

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

    distances = calculate_distances(geometries, betas)

    plot_distances(geometries, betas, distances, figsize=figsize, dpi=dpi, save_to=save_to)
