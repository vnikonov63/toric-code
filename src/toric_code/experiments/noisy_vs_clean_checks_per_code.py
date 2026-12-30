import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator, NullLocator

from toric_code.core import ToricCode
from toric_code.stim_interface import memory_circuit
from toric_code.logical_error_rate import (logical_error_rate,
                                           logical_error_interval)
from toric_code.experiments.logical_error_rate import round_count

# ============================================================
# I - Default parameters.
# ============================================================
GEOMETRY = (5, 5, 0)
ERROR_RATE = 0.02
SYNDROME_EXTRACTION_ROUNDS = "d"                # an int, or "d" for the distance
MAX_SHOTS = 50_000
MAX_ERRORS = 1_000
BATCH = 5_000
SEED = 123
DEFAULT_UNCERTAINTY = True
SCALES = ("linear", "log")

# Colour, marker and line for each check model.
CHECK_STYLES = {
    'perfect': ("C0", "o", "-"),
    'noisy': ("C3", "s", "--"),
}

FIGURE_SIZE = (15, 10)
RESOLUTION = 200


# ============================================================
# II - Logic. How does one code fail as the memory is held for
# more rounds, with perfect checks and with checks as noisy as
# the data?
# ============================================================
def calculate_failure_by_round(geometry=GEOMETRY, p=ERROR_RATE,
                               max_shots=MAX_SHOTS, max_errors=MAX_ERRORS,
                               batch=BATCH, seed=SEED, progress=False,
                               syndrome_extraction_rounds=SYNDROME_EXTRACTION_ROUNDS):
    """Sample one code for a growing number of rounds, with perfect and with noisy checks.

    Parameters
    ----------
    geometry : tuple or ToricCode, optional
        The lattice to study, as an (alpha, delta, beta) triple or a ToricCode.

    p : float, optional
        Data error rate, also used as the measurement error rate of the noisy
        checks.

    max_shots : int, optional
        Most shots to sample at any one point.

    max_errors : int, optional
        Failures after which a point stops early.

    batch : int, optional
        Shots sampled per batch.

    seed : int, optional
        Random seed for reproducibility.

    progress : bool, optional
        Print each point as it finishes.

    syndrome_extraction_rounds : int or "d", optional
        Largest number of rounds to sample, or "d" to use the code's distance.

    Returns
    -------
    tuple
        The ToricCode studied, and a dict mapping 'perfect' and 'noisy' to
        their list of points.
    """

    code = geometry if isinstance(geometry, ToricCode) else ToricCode(*geometry)
    last_round = round_count(syndrome_extraction_rounds, code)

    curves = {}

    for checks, q in (('perfect', 0.0), ('noisy', float(p))):
        points = []

        for rounds in range(1, last_round + 1):

            rate, errors, shots = logical_error_rate(
                memory_circuit(code, p, q, rounds),
                max_shots=max_shots,
                max_failures=max_errors,
                batch=batch,
                seed=seed,
            )

            points.append({
                'rounds': rounds,
                'q': q,
                'rate': rate,
                'errors': errors,
                'shots': shots,
                'max_shots': max_shots,
                'max_errors': max_errors,
            })

            if progress:
                print(f"{checks} checks, {rounds} round(s): "
                      f"{errors}/{shots} = {rate:.3e}")

        curves[checks] = points

    return code, curves


# ============================================================
# III - Plot the failure of the memory against its length.
# ============================================================
def check_label(checks, p):
    """Name a check model for the legend, with the q it was run at."""

    if checks == 'perfect':
        return "perfect checks, $q = 0$"

    return rf"noisy checks, $q = p = {p * 100:.3g}\%$"


def failure_line(code, curves):
    """State the whole-experiment failure the task asks to report.

    Returns
    -------
    str
        The failure of each model after the last round, and the factor between them.
    """

    ends = {checks: points[-1]['rate'] for checks, points in curves.items()}

    parts = [f"{ends[checks] * 100:.3g}% with {checks} checks"
             for checks in curves]

    last_round = curves['perfect'][-1]['rounds']
    length = f"$d = {code.d}$" if last_round == code.d else f"{last_round}"

    summary = f"failure after {length} rounds: " + ", ".join(parts)

    if ends.get('perfect'):
        factor = ends['noisy'] / ends['perfect']
        summary += f"  ·  noisy checks cost a factor of {factor:.2g}"

    return summary


def parameter_line(code, curves):
    """Describe the sampling budget the curves were drawn from."""

    budget = max(point['max_shots']
                 for points in curves.values() for point in points)

    last_round = curves['perfect'][-1]['rounds']

    return (f"{code.n} qubits  ·  rounds 1 to {last_round}  ·  "
            f"up to {budget:,} shots per point")


def fix_percentages(ax, yticks, yscale):
    """Put exactly these percentages on the failure axis, and fit the axis to them.

    The range depends on yticks alone, so figures given the same ones can be
    compared by eye.
    """

    low, high = min(yticks), max(yticks)

    if low == high or low < 0 or high > 1:
        raise ValueError("yticks must be at least two different rates between "
                         f"0 and 1, so 0.02 for 2%, got {yticks!r}.")

    if yscale == "log" and low == 0:
        raise ValueError("yticks cannot include 0 on a log scale.")

    ax.set_yticks(yticks)
    ax.yaxis.set_minor_locator(NullLocator())

    # A little room, to keep the end markers off the spines.
    if yscale == "log":
        room = (high / low) ** 0.04
        ax.set_ylim(low / room, high * room)
    else:
        room = 0.04 * (high - low)
        ax.set_ylim(low - room, high + room)


def plot_failure_by_round(code, p, curves, uncertainty=DEFAULT_UNCERTAINTY,
                          yscale="linear", figsize=FIGURE_SIZE,
                          dpi=RESOLUTION, save_to=None, yticks=None):
    """Plot the logical error rate against the number of rounds, one curve per check model.

    Parameters
    ----------
    code : ToricCode
        The code the curves belong to, as calculate_failure_by_round returns.

    p : float
        The data error rate both models were run at, for the legend.

    curves : dict
        The points of either model, as calculate_failure_by_round returns.

    uncertainty : bool, optional
        Shade the likelihood-ratio interval around each curve.

    yscale : {'linear', 'log'}, optional
        Scale of the failure axis.

    figsize : tuple of float, optional
        Width and height of the figure in inches.

    dpi : int, optional
        Resolution in dots per inch.

    save_to : str or pathlib.Path, optional
        Where to write the figure.

    yticks : list of float, optional
        The percentages to show on the failure axis, as rates: 0.02 for 2%. The
        axis runs from the lowest to the highest. Chosen from the data if left out.

    Returns
    -------
    None
        Displays the figure.
    """

    if yscale not in SCALES:
        raise ValueError(f"yscale must be one of {SCALES}, not {yscale!r}.")

    fig, ax = plt.subplots(figsize=figsize, dpi=dpi, layout="constrained")

    for checks, points in curves.items():
        colour, marker, dashes = CHECK_STYLES[checks]
        rounds = [point['rounds'] for point in points]

        ax.plot(
            rounds,
            [point['rate'] for point in points],
            marker=marker,
            linestyle=dashes,
            color=colour,
            label=check_label(checks, p),
        )

        if uncertainty:
            bounds = [logical_error_interval(point['errors'], point['shots'])
                      for point in points]

            ax.fill_between(
                rounds,
                [low for low, _, _ in bounds],
                [high for _, _, high in bounds],
                color=colour,
                alpha=0.15,
                linewidth=0,
            )

    ax.set_yscale(yscale)
    ax.set_xmargin(0.03)                        # keep the end markers off the spines
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v * 100:.3g}%"))

    if yticks is not None:
        fix_percentages(ax, yticks, yscale)

    ax.set(
        xlabel="Rounds of syndrome extraction",
        ylabel="Logical error rate over the whole memory experiment",
    )

    ax.set_title(
        rf"Noisy vs Clean Checks on the $[[{code.n}, {code.k}, {code.d}]]$ code,"
        rf" $\alpha={code.alpha}$ $\delta={code.delta}$ $\beta={code.beta}$"
        "\n" + failure_line(code, curves)
        + "\n" + parameter_line(code, curves),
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
def run(geometry=GEOMETRY, p=ERROR_RATE, max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS, batch=BATCH, seed=SEED, progress=False,
        uncertainty=DEFAULT_UNCERTAINTY, yscale="linear",
        figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None,
        syndrome_extraction_rounds=SYNDROME_EXTRACTION_ROUNDS, yticks=None):
    """Plot how one code fails over more rounds, with perfect and with noisy checks.

    Parameters
    ----------
    geometry : tuple or ToricCode, optional
        The lattice to study, as an (alpha, delta, beta) triple or a ToricCode.

    p : float, optional
        Data error rate, also used as the measurement error rate of the noisy
        checks.

    max_shots : int, optional
        Most shots to sample at any one point.

    max_errors : int, optional
        Failures after which a point stops early.

    batch : int, optional
        Shots sampled per batch.

    seed : int, optional
        Random seed for reproducibility.

    progress : bool, optional
        Print each point as it finishes.

    uncertainty : bool, optional
        Shade the likelihood-ratio interval around each curve.

    yscale : {'linear', 'log'}, optional
        Scale of the failure axis.

    figsize : tuple of float, optional
        Width and height of the figure in inches.

    dpi : int, optional
        Resolution in dots per inch.

    save_to : str or pathlib.Path, optional
        Where to write the figure.

    syndrome_extraction_rounds : int or "d", optional
        Largest number of rounds to sample, or "d" to use the code's distance.

    yticks : list of float, optional
        The percentages to show on the failure axis, as rates: 0.02 for 2%. The
        axis runs from the lowest to the highest. Chosen from the data if left out.
    """

    code, curves = calculate_failure_by_round(
        geometry, p, max_shots=max_shots, max_errors=max_errors,
        batch=batch, seed=seed, progress=progress,
        syndrome_extraction_rounds=syndrome_extraction_rounds)

    plot_failure_by_round(code, p, curves, uncertainty=uncertainty,
                          yscale=yscale, figsize=figsize, dpi=dpi,
                          save_to=save_to, yticks=yticks)
