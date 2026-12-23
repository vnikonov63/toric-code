import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from toric_code.experiments.logical_error_rate import (
    calculate_logical_error_rates,
    draw_geometry_curves,
    geometry_colours,
    group_by_geometry,
    noise_description,
    parameter_line,
    percentage_axis,
)

# ============================================================
# I - Default parameters.
# ============================================================
PROBABILITIES = np.linspace(0.04, 0.16, 13)
GEOMETRIES = [(3, 3, 0), (5, 5, 0), (7, 7, 0)]
Q = 0.0
DEFAULT_UNCERTAINTY = True
MAX_SHOTS = 50_000
MAX_ERRORS = 1_000
BATCH = 5_000
SEED = 123
SCALES = ("log", "linear")
BAND_COLOUR = "0.35"
BAND_ALPHA = 0.10
EDGE_WIDTH = 1.0
CROSSING_WIDTH = 0.8
FIGURE_SIZE = (15, 6)
RESOLUTION = 200

# ==============================================================
# II - Logic.  Where does a larger code stop paying for itself?
# ==============================================================
def failure_rate(record):
    """The logical error rate of a point, floored at one failure in its shots.

    A point that saw no failure at all sits on zero, which says only that the
    rate is below what its shots could resolve.  One failure in those shots is
    the closest honest stand-in, and keeps the point on a logarithmic axis.
    """

    return max(record['rate'], 1.0 / record['shots'])


def interpolate_crossing(p0, gap0, p1, gap1):
    """Where between two sampled error rates the gap changes sign.

    The gap is a log ratio, so it is interpolated against log p where both
    ends are positive, and against p itself when the sweep starts at p = 0.
    """

    share = -gap0 / (gap1 - gap0)

    if p0 > 0 and p1 > 0:
        return float(np.exp(np.log(p0) + share * (np.log(p1) - np.log(p0))))

    return float(p0 + share * (p1 - p0))


def curve_crossings(small, large):
    """The error rates at which the smaller code overtakes the larger one.

    Both arguments map a physical error rate to a logical one.  The gap
    log(large) - log(small) is negative while distance is still paying for
    itself, and turns positive once the larger code fails more often than the
    smaller one; each upward sign change is one crossing.  A pair can cross
    more than once if the two curves are close and the sampling is noisy, so
    every crossing is kept rather than only the first.
    """

    ps = sorted(set(small) & set(large))
    gaps = [np.log(large[p]) - np.log(small[p]) for p in ps]

    return [
        interpolate_crossing(p0, gap0, p1, gap1)
        for (p0, gap0), (p1, gap1) in zip(zip(ps, gaps), zip(ps[1:], gaps[1:]))
        if gap0 < 0 <= gap1
    ]


def pairwise_crossings(records):
    """Every crossing between two geometries of different distance.

    Each pair of codes is taken with the lower distance first, and contributes
    the physical error rates at which that lower-distance code starts to
    outperform the higher-distance one.  Pairs of equal distance are left out:
    neither of them is the one that distance is meant to beat.

    Parameters
    ----------
    records : list of dict
        The collected points, as calculate_logical_error_rates returns them.

    Returns
    -------
    list of dict
        One entry per crossing, carrying the error rate p at which it happens
        and the two geometry keys it belongs to, lowest p first.
    """

    groups = group_by_geometry(records)

    curves = {
        key: {record['p']: failure_rate(record)
              for record in points if record['p'] > 0}
        for key, points in groups.items()
    }

    keys = list(curves)
    crossings = []

    for index, first in enumerate(keys):
        for second in keys[index + 1:]:

            if first[-1] == second[-1]:         # same distance: nothing to show
                continue

            small, large = sorted((first, second), key=lambda key: key[-1])

            crossings += [
                {'p': p, 'small': small, 'large': large}
                for p in curve_crossings(curves[small], curves[large])
            ]

    return sorted(crossings, key=lambda crossing: crossing['p'])


def threshold_band(records):
    """The lowest and highest pairwise crossing, as an interval in p.

    This is the estimate itself: below the lower end every pair of codes still
    rewards distance, above the upper end none of them does, and in between
    the family is changing its mind.  Returns None when nothing crosses in the
    sampled range, which usually means the sweep stopped short of the
    threshold on one side or the other.
    """

    crossings = [crossing['p'] for crossing in pairwise_crossings(records)]

    return (min(crossings), max(crossings)) if crossings else None

# ============================================================
# III - Plot the curves and the threshold region.
# ============================================================
def plot_threshold(records, uncertainty=DEFAULT_UNCERTAINTY,
                   xscale="linear", yscale="log", figsize=FIGURE_SIZE,
                   dpi=RESOLUTION, save_to=None):
    """Plot one curve per geometry, with the threshold region shaded on the
    physical error rate axis.

    The curves are the ones of the physical error rate vs logical error rate
    experiment, drawn the same way and shaded with the same likelihood-ratio
    interval.  On top of them, every pairwise crossing is marked with a faint
    vertical line, and the span from the lowest to the highest is shaded: that
    span is the estimated threshold, and the dashed lines are its ends.

    Parameters
    ----------
    records : list of dict
        The collected points, as calculate_logical_error_rates returns them.

    uncertainty : bool, optional
        Shade the uncertainty band around every curve.  Defaults to
        DEFAULT_UNCERTAINTY.

    xscale : {'linear', 'log'}, optional
        Scale of the physical error rate axis.  Linear by default: the sweep
        is a narrow window around the crossing, and a linear axis labels it
        evenly, which a logarithmic one does not inside a single decade.

    yscale : {'log', 'linear'}, optional
        Scale of the logical error rate axis.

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

    for name, scale in (("xscale", xscale), ("yscale", yscale)):
        if scale not in SCALES:
            raise ValueError(f"{name} must be one of {SCALES}, got {scale!r}.")

    fig, ax = plt.subplots(figsize=figsize, dpi=dpi, layout="constrained")

    groups = group_by_geometry(records)
    colours = geometry_colours(groups)

    draw_geometry_curves(ax, groups, colours, uncertainty=uncertainty)

    crossings = pairwise_crossings(records)
    band = (crossings[0]['p'], crossings[-1]['p']) if crossings else None

    if band is not None:

        ax.axvspan(*band, color=BAND_COLOUR, alpha=BAND_ALPHA, zorder=0)

        for crossing in crossings:
            ax.axvline(crossing['p'], color=BAND_COLOUR, linestyle=':',
                       linewidth=CROSSING_WIDTH, alpha=0.7, zorder=0)

        for edge in band:
            ax.axvline(edge, color=BAND_COLOUR, linestyle='--',
                       linewidth=EDGE_WIDTH, zorder=0)

    ax.set_xscale(xscale)
    ax.set_yscale(yscale)

    percentage_axis(ax.xaxis, xscale, [record['p'] for record in records])
    percentage_axis(ax.yaxis, yscale, [record['rate'] for record in records])

    ax.set_title(
        f"Threshold Estimation, {noise_description(records)}\n"
        f"{threshold_line(records, crossings, band)}\n"
        f"{parameter_line(records, xscale, yscale)}",
        fontsize=10,
        fontweight="bold",
    )

    ax.set_xlabel(r"Physical Error Rate $p_\mathrm{phys}$")
    ax.set_ylabel("Logical Error Rate per Shot $p_L$")

    ax.grid(which='major', alpha=0.4)
    ax.grid(which='minor', alpha=0.15)

    # The geometry curves were labelled as they were drawn; the region is the
    # only handle this figure has to add.
    handles = ax.get_legend_handles_labels()[0]

    if band is not None:
        handles = handles + [Patch(facecolor=BAND_COLOUR, alpha=BAND_ALPHA,
                                   edgecolor=BAND_COLOUR, linestyle='--',
                                   label="estimated threshold")]

    ax.legend(handles=handles, title="Geometry", fontsize=9)

    if save_to is not None:
        fig.savefig(save_to, dpi=dpi, bbox_inches="tight")

    plt.show()


def threshold_line(records, crossings, band):
    """Spell out the estimate, and how many pairs of codes it rests on."""

    distances = sorted({key[-1] for key in group_by_geometry(records)})
    names = ", ".join(str(d) for d in distances)

    if band is None and len(distances) < 2:
        return (f"only distance {names} here: an estimate needs codes of at "
                "least two distances")

    if band is None:
        return (f"no crossing between distances {names} in this range: "
                "the threshold is outside the sweep")

    span = (f"threshold between $p = {100 * band[0]:.2f}\\%$ "
            f"and ${100 * band[1]:.2f}\\%$")

    pairs = len({(crossing['small'], crossing['large'])
                 for crossing in crossings})

    return (f"{span}  ·  {len(crossings)} crossings over {pairs} pairs of "
            f"codes  ·  distances {names}")


# ============================================================
# IV - Run experiment.
# ============================================================
def run(probabilities=PROBABILITIES, geometries=GEOMETRIES, q=Q,
        max_shots=MAX_SHOTS, max_errors=MAX_ERRORS, batch=BATCH, seed=SEED,
        progress=False, uncertainty=DEFAULT_UNCERTAINTY, xscale="linear",
        yscale="log", figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Estimate the threshold of a family of codes from where their curves cross.

    The threshold belongs to the family, not to any one code: it is the
    physical error rate below which a larger distance lowers the logical error
    rate and above which it no longer does.  Sweeping p for geometries of
    several distances makes that visible as a crossing, and the geometries
    given here are the family the estimate is made from.

    The sweep is the one of the physical error rate vs logical error rate
    experiment, so its sampling parameters mean the same thing here.  Choose
    the probabilities to sit around the crossing: a sweep that stops short of
    it on either side has no crossing to report.

    Parameters
    ----------
    probabilities : float or array of float, optional
        Values of p to sweep, each handed to memory_circuit as its data error
        probability.

    geometries : list of tuple, optional
        The lattices the estimate is made from, as (alpha, delta, beta)
        triples or ToricCode objects.  At least two distances are needed; two
        codes of the same distance never cross in the sense meant here.

    q : float, optional
        Stabilizer measurement error probability, shared by every point.  The
        threshold is a property of the noise model too, so a noisy sweep
        answers a different question from a noiseless one.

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
        Shade the uncertainty band around every curve.

    xscale : {'linear', 'log'}, optional
        Scale of the physical error rate axis.

    yscale : {'log', 'linear'}, optional
        Scale of the logical error rate axis.

    figsize : tuple of float, optional
        Width and height of the figure in inches.

    dpi : int, optional
        Resolution in dots per inch.

    save_to : str or pathlib.Path, optional
        Where to write the figure.
    """

    records = calculate_logical_error_rates(
        probabilities, geometries, q=q, max_shots=max_shots,
        max_errors=max_errors, batch=batch, seed=seed, progress=progress)

    plot_threshold(records, uncertainty=uncertainty, xscale=xscale,
                   yscale=yscale, figsize=figsize, dpi=dpi, save_to=save_to)
