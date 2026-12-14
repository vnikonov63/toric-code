
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

from toric_code.lattice import twisted_lattice


# ============================================================
# SHORTEST NON-CONTRACTIBLE CYCLE
# ============================================================

def distance(lattice):
    """Calculate the length of the shortest non-contractible cycle.
    
        Parameters
    ----------
    lattice : dict
        Dictionary describing the twisted torus geometry.

    Returns
    -------
    int
        Length of the shortest non-contractible cycle.
    """

    alpha = lattice["alpha"]
    delta = lattice["delta"]
    beta = lattice["beta"]

    # The vertical loop is unaffected by the twist.
    best = delta

    # Only values of m satisfying m * alpha <= delta can improve the bound.
    for m in range(1, delta // alpha + 1):

        # Vertical displacement after crossing the twisted boundary m times.
        remainder = (m * beta) % delta

        # Shortest vertical displacement back to the starting point.
        vertical = min(remainder, delta - remainder)

        # Total cycle length.
        best = min(best, m * alpha + vertical)

    return best


# ============================================================
# DISTANCE AS A FUNCTION OF TWIST PARAMETER
# ============================================================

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
            lattice = twisted_lattice(alpha, delta, beta)
            geometry_distances.append(distance(lattice))

        distances.append(geometry_distances)

    return distances


# ============================================================
# PLOT DISTANCES
# ============================================================

def plot_distances(geometries, betas, distances):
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

    Returns
    -------
    None
        Displays a plot comparing the distances for the different
        lattice geometries.
    """

    fig, ax = plt.subplots(figsize=(7.5, 4), layout="constrained")


    for i, ((alpha, delta), geometry_distances) in enumerate(
        zip(geometries, distances)
    ):
        label = (
            rf"Standard periodic torus ($\alpha={alpha}$, $\delta={delta}$)"
            if i == 0
            else rf"Twisted torus ($\alpha={alpha}$, $\delta={delta}$)"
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

    ax.set(
        xlabel=r"Twist parameter $\beta$",
        ylabel="Distance $d$",
    )

    ax.grid(alpha=0.2)

    ax.legend(
        bbox_to_anchor=(0.5, -0.15),
        loc="upper center",
        ncol=2,
        frameon=False,
    )

    plt.show()

