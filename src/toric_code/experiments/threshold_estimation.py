import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from toric_code.experiments.logical_error_rate import (
    calculate_logical_error_rates,
    circuit_description,
    draw_geometry_curves,
    geometry_colours,
    group_by_geometry,
    parameter_line,
    percentage_axis,
)

# ============================================================
# I - Default parameters.
# ============================================================
PROBABILITIES = np.linspace(0.04, 0.16, 13)
GEOMETRIES = [(3, 3, 0), (5, 5, 0), (7, 7, 0)]
DEFAULT_UNCERTAINTY = True
MAX_SHOTS = 50_000
MAX_ERRORS = 1_000
BATCH = 5_000
SEED = 123
SCALES = ("log", "linear")
FIGURE_SIZE = (15, 6)
RESOLUTION = 200

# ==============================================================
# II - Logic.  Where does a larger code stop paying for itself?
# ==============================================================
def failure_rate(record):
    """The logical error rate of a point, floored at one failure in its shots.
    """

    return max(record['rate'], 1.0 / record['shots'])


def interpolate_crossing(p0, gap0, p1, gap1):
    """Where between two sampled error rates the gap changes sign.
    """

    share = -gap0 / (gap1 - gap0)

    if p0 > 0 and p1 > 0:
        return float(np.exp(np.log(p0) + share * (np.log(p1) - np.log(p0))))

    return float(p0 + share * (p1 - p0))


def curve_crossing(small, large):
    """The error rate at which the smaller code starts to overtake the larger.
    """

    ps = sorted(set(small) & set(large))
    gaps = [np.log(large[p]) - np.log(small[p]) for p in ps]

    for (p0, gap0), (p1, gap1) in zip(zip(ps, gaps), zip(ps[1:], gaps[1:])):
        if gap0 < 0 <= gap1:
            return interpolate_crossing(p0, gap0, p1, gap1)

    return None


def pairwise_crossings(records):
    """Every crossing between two geometries of different distance.

    Parameters
    ----------
    records : list of dict
        The collected points, as calculate_logical_error_rates returns them.

    Returns
    -------
    list of dict
        The error rate and two geometry keys of each crossing, lowest p first.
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

            p = curve_crossing(curves[small], curves[large])

            if p is not None:
                crossings.append({'p': p, 'small': small, 'large': large})

    return sorted(crossings, key=lambda crossing: crossing['p'])


def threshold_band(records):
    """The lowest and highest pairwise crossing, as an interval in p.
    """

    crossings = [crossing['p'] for crossing in pairwise_crossings(records)]

    return (min(crossings), max(crossings)) if crossings else None

# ============================================================
# III - Plot the curves and the threshold region.
# ============================================================
def draw_threshold_band(ax, crossings):
    """Shade the threshold region on the physical error rate axis of ax.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        The axes to draw on.

    crossings : list of dict
        The crossings, as pairwise_crossings returns them.

    Returns
    -------
    tuple of float or None
        The lowest and highest crossing.
    """

    if not crossings:
        return None

    band = (crossings[0]['p'], crossings[-1]['p'])

    ax.axvspan(*band, color="0.35", alpha=0.1, zorder=0)

    for edge in band:
        ax.axvline(edge, color="0.35", linestyle='--',
                   linewidth=1.0, zorder=0)

    return band


def band_text(band):
    """Spell out a threshold region, or say that there is none."""

    if band is None:
        return "no crossing in this range"

    return (f"threshold between $p = {100 * band[0]:.2f}\\%$ "
            f"and ${100 * band[1]:.2f}\\%$")


def band_patch():
    """The legend handle for the shaded region."""

    return Patch(facecolor="0.35", alpha=0.1,
                 edgecolor="0.35", linestyle='--',
                 label="estimated threshold")


def plot_threshold(records, uncertainty=DEFAULT_UNCERTAINTY,
                   xscale="linear", yscale="log", figsize=FIGURE_SIZE,
                   dpi=RESOLUTION, save_to=None):
    """Plot one curve per geometry, with the threshold region shaded.

    Parameters
    ----------
    records : list of dict
        The collected points, as calculate_logical_error_rates returns them.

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
    band = draw_threshold_band(ax, crossings)

    ax.set_xscale(xscale)
    ax.set_yscale(yscale)

    percentage_axis(ax.xaxis, xscale, [record['p'] for record in records])
    percentage_axis(ax.yaxis, yscale, [record['rate'] for record in records])

    ax.set_title(
        f"Threshold Estimation, {circuit_description(records)}\n"
        f"{threshold_line(records, crossings, band)}\n"
        f"{parameter_line(records, xscale, yscale)}",
        fontsize=10,
        fontweight="bold",
    )

    ax.set_xlabel(r"Physical Error Rate $p_\mathrm{phys}$")
    ax.set_ylabel("Logical Error Rate per Shot $p_L$")

    ax.grid(which='major', alpha=0.4)
    ax.grid(which='minor', alpha=0.15)

    # The curves already have labels, so only the region needs a handle.
    handles = ax.get_legend_handles_labels()[0]

    if band is not None:
        handles = handles + [band_patch()]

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

    span = band_text(band)

    return (f"{span}  ·  {len(crossings)} pairs of codes crossing  ·  "
            f"distances {names}")


# ============================================================
# IV - Run experiment.
# ============================================================
def run(probabilities=PROBABILITIES, geometries=GEOMETRIES,
        max_shots=MAX_SHOTS, max_errors=MAX_ERRORS, batch=BATCH, seed=SEED,
        progress=False, uncertainty=DEFAULT_UNCERTAINTY, xscale="linear",
        yscale="log", figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Estimate the threshold of a family of codes from where their curves cross.

    Parameters
    ----------
    probabilities : float or array of float, optional
        Physical error rates to sweep.

    geometries : list of tuple, optional
        The lattices to compare, which must have at least two different
        distances.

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
        probabilities, geometries, max_shots=max_shots,
        max_errors=max_errors, batch=batch, seed=seed, progress=progress)

    plot_threshold(records, uncertainty=uncertainty, xscale=xscale,
                   yscale=yscale, figsize=figsize, dpi=dpi, save_to=save_to)
