import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.ticker import MaxNLocator

from toric_code.core import ToricCode, geometries, shortest_loop
from toric_code.stim_interface import memory_circuit
from toric_code.logical_error_rate import logical_error_rate

# ============================================================
# I - Default parameters.
# ============================================================
PHYSICAL_QUBITS = 72
ERROR_RATE = 0.02                               # p, the data error
CHECK_ERROR_RATE = "p"                          # q: a number, or "p" to follow p
ROUNDS = "d"                                    # an int, or "d" for the distance

MAX_SHOTS = 10_000
MAX_ERRORS = 500
BATCH = 5_000
SEED = 123

FIGURE_SIZE = (15, 6)
RESOLUTION = 200


# ============================================================
# II - Calculate the logical error rates.
# ============================================================
def calculate_error_rates(physical_qubits=PHYSICAL_QUBITS, p=ERROR_RATE,
                        q=CHECK_ERROR_RATE, rounds=ROUNDS,
                        max_shots=MAX_SHOTS, max_errors=MAX_ERRORS,
                        batch=BATCH, seed=SEED, progress=False):
    """Sample every code on a fixed number of qubits through the same circuit.

    Parameters
    ----------
    physical_qubits : int
        Number of physical qubits n, which must be even.

    p : float, optional
        Probability of a physical Z error per qubit per round.

    q : float or "p", optional
        Probability of a measurement error, or "p" to match the data error.

    rounds : int or "d", optional
        Rounds of syndrome extraction, or "d" to use each code's distance.

    max_shots : int, optional
        Most shots to sample per cell.

    max_errors : int, optional
        Failures after which a cell stops early.

    batch : int, optional
        Shots sampled per batch.

    seed : int, optional
        Random seed for reproducibility.

    progress : bool, optional
        Print each cell as it finishes.

    Returns
    -------
    lattices : list of tuple
        The (alpha, delta) geometries, one per row of the grid.

    grid : numpy.ndarray
        Logical error rates indexed by [row, beta], NaN where there is no
        valid code.

    cells : list of dict
        The geometry, distance, circuit and counts of each sampled cell.
    """

    if q != "p" and isinstance(q, str):
        raise ValueError(f'q must be a number or "p", not {q!r}.')

    if rounds != "d" and (isinstance(rounds, str) or rounds < 1):
        raise ValueError(
            f'rounds must be a positive integer or "d", not {rounds!r}.')

    noise = float(p) if q == "p" else float(q)

    lattices = geometries(physical_qubits)
    widest = max(delta for _, delta in lattices)

    grid = np.full((len(lattices), widest), np.nan)
    cells = []

    for row, (alpha, delta) in enumerate(lattices):
        for beta in range(delta):

            # Distance 1 is not a code: some checks would repeat a qubit.
            if shortest_loop(alpha, delta, beta) < 2:
                continue

            code = ToricCode(alpha, delta, beta)
            repeats = code.d if rounds == "d" else int(rounds)

            rate, errors, shots = logical_error_rate(
                memory_circuit(code, p, noise, repeats),
                max_shots=max_shots,
                max_failures=max_errors,
                batch=batch,
                seed=seed,
            )

            grid[row, beta] = rate

            cells.append({
                'alpha': alpha, 'delta': delta, 'beta': beta,
                'row': row, 'd': code.d,
                'p': float(p), 'q': noise, 'rounds': repeats,
                'rate': rate, 'errors': errors, 'shots': shots,
                'max_shots': max_shots,
            })

            if progress:
                print(f"alpha={alpha} delta={delta} beta={beta} "
                    f"d={code.d} rounds={repeats}: "
                    f"{errors}/{shots} = {rate:.3e}")

    return lattices, grid, cells


def best_cell(cells):
    """The cell with the lowest logical error rate.

    Parameters
    ----------
    cells : list of dict
        The sampled cells, as calculate_error_rates returns them.

    Returns
    -------
    dict or None
        The best cell, or None if there were none.
    """

    if not cells:
        return None

    return min(cells, key=lambda cell: cell['rate'])


# ============================================================
# III - Plot the logical error rates.
# ============================================================
def title_lines(physical_qubits, cells):
    """The figure's title: the qubit count, then the circuit settings."""

    p = cells[0]['p']
    q = cells[0]['q']
    rounds = cells[0]['rounds']

    checks = "$q = p$" if q == p else rf"$q = {q * 100:.3g}\%$"

    if all(cell['rounds'] == cell['d'] for cell in cells):
        length = "each code runs syndrome extraction distance number of times"
    else:
        length = ("each code runs syndrome extraction "
                f"{rounds} time{'s' if rounds > 1 else ''}")

    return (f"Logical error rate accross every geometry on {physical_qubits} qubits\n"
            rf"$p = {p * 100:.3g}\%$, {checks}, {length}")


def plot_error_rates(lattices, grid, physical_qubits, cells,
                    figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Plot the logical error rates as a heatmap, marking the best code.

    Parameters
    ----------
    lattices : list of tuple
        The (alpha, delta) geometries, one per row of the grid.

    grid : numpy.ndarray
        Logical error rates, as calculate_error_rates returns them.

    physical_qubits : int
        Number of physical qubits n, used for the title.

    cells : list of dict
        The sampled cells, used to describe the circuit in the title.

    figsize : tuple of float, optional
        Width and height of the figure in inches.

    dpi : int, optional
        Resolution in dots per inch.

    save_to : str or pathlib.Path, optional
        Where to write the figure.

    Returns
    -------
    None
        Displays the heatmap, and saves it if save_to was given.
    """

    fig, ax = plt.subplots(figsize=figsize, dpi=dpi, layout="constrained")

    # Zero has no logarithm, so cells that never failed get a small floor.
    floor = min(1 / cell['shots'] for cell in cells)
    shown = np.where(grid > 0, grid, floor)
    shown[np.isnan(grid)] = np.nan

    mesh = ax.pcolormesh(shown, cmap="viridis_r",
                        norm=LogNorm(vmin=np.nanmin(shown),
                                    vmax=np.nanmax(shown)))

    # Mark the best code at the centre of its cell.
    best = best_cell(cells)

    ax.scatter(
        best['beta'] + 0.5,
        best['row'] + 0.5,
        marker="*",
        s=90,
        color="white",
        edgecolor="black",
        linewidth=0.4,
        zorder=3,
        label=rf"lowest logical error rate $p_L = {best['rate'] * 100:.3g}\%$",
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
        title_lines(physical_qubits, cells),
        fontsize=10,
        fontweight="bold",
    )

    ax.legend(
        bbox_to_anchor=(0.5, -0.6 / figsize[1]),
        loc="upper center",
        frameon=False,
    )

    fig.colorbar(mesh, label="Logical error rate")

    if save_to is not None:
        fig.savefig(save_to, dpi=dpi, bbox_inches="tight")

    plt.show()


# ============================================================
# IV - Run experiment.
# ============================================================
def run(physical_qubits=PHYSICAL_QUBITS, p=ERROR_RATE, q=CHECK_ERROR_RATE,
        rounds=ROUNDS, max_shots=MAX_SHOTS, max_errors=MAX_ERRORS,
        batch=BATCH, seed=SEED, progress=False,
        figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Plot the logical error rate of every code on a fixed number of qubits.

    Parameters
    ----------
    physical_qubits : int, optional
        Number of physical qubits n, which must be even.

    p : float, optional
        Probability of a physical Z error per qubit per round.

    q : float or "p", optional
        Probability of a measurement error, or "p" to match the data error.

    rounds : int or "d", optional
        Rounds of syndrome extraction, or "d" to use each code's distance.

    max_shots : int, optional
        Most shots to sample per cell.

    max_errors : int, optional
        Failures after which a cell stops early.

    batch : int, optional
        Shots sampled per batch.

    seed : int, optional
        Random seed for reproducibility.

    progress : bool, optional
        Print each cell as it finishes.

    figsize : tuple of float, optional
        Width and height of the figure in inches.

    dpi : int, optional
        Resolution in dots per inch.

    save_to : str or pathlib.Path, optional
        Where to write the figure.
    """

    lattices, grid, cells = calculate_error_rates(
        physical_qubits, p=p, q=q, rounds=rounds, max_shots=max_shots,
        max_errors=max_errors, batch=batch, seed=seed, progress=progress)

    plot_error_rates(lattices, grid, physical_qubits, cells,
                    figsize=figsize, dpi=dpi, save_to=save_to)
