import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, NullFormatter

from toric_code.core import ToricCode
from toric_code.stim_interface import memory_circuit
from toric_code.logical_error_rate import (logical_error_rate,
                                           logical_error_interval)

# ============================================================
# I - Default parameters.
# ============================================================
PROBABILITIES = np.linspace(0, 0.3, 10)
GEOMETRIES = [(3, 3, 0), (5, 5, 0), (7, 7, 0), (9, 9, 0)]
Q = 0.0
DEFAULT_UNCERTAINTY = True
MAX_SHOTS = 100_000
MAX_ERRORS = 500
BATCH = 5_000
SEED = 123
SCALES = ("log", "linear")
EXTREME_ORDERS = ("highest", "lowest")
TIE_COLOUR = "0.6"
FIGURE_SIZE = (15, 6)
RESOLUTION = 200

# ==============================================================
# II - Logic.  How often does a memory round fail, as the
# physical error rate and the geometry change?
# ==============================================================
def calculate_logical_error_rates(probabilities=PROBABILITIES,
                                  geometries=GEOMETRIES, q=Q,
                                  max_shots=MAX_SHOTS, max_errors=MAX_ERRORS,
                                  batch=BATCH, seed=SEED, progress=False):
    """Sample and decode a memory circuit over a grid of geometries and error
    rates.

    Every (geometry, error rate) pair is sampled by
    :func:`toric_code.logical_error_rate.logical_error_rate`, which stops early
    once it has seen max_errors failures.  The cheap points therefore do not
    cost the full max_shots: at a high physical error rate 500 failures arrive
    long before 100,000 shots do.

    The measurement noise q is one number for the whole sweep, so a run is
    either noiseless or noisy throughout; only p varies along a curve.

    Parameters
    ----------
    probabilities : float or array of float, optional
        Values of p to sweep, each handed to memory_circuit as its data error
        probability.  Defaults to PROBABILITIES.

    geometries : list of tuple, optional
        The lattices to compare, as (alpha, delta, beta) triples or ToricCode
        objects.  Defaults to GEOMETRIES.

    q : float, optional
        Stabilizer measurement error probability, as memory_circuit takes it,
        shared by every point.  Defaults to Q, a noiseless circuit.

    max_shots : int, optional
        Most shots to sample at any one point.  Defaults to MAX_SHOTS.

    max_errors : int, optional
        Failures after which a point stops early.  Defaults to MAX_ERRORS.

    batch : int, optional
        Shots sampled per batch.  Defaults to BATCH.

    seed : int, optional
        Random seed for reproducibility.  Defaults to SEED.

    progress : bool, optional
        Print each point as it finishes.

    Returns
    -------
    list of dict
        One entry per point, carrying its shot and error counts along with the
        geometry, the code parameters, the probabilities it was run at and
        the sampling budget it was given.
    """

    codes = [c if isinstance(c, ToricCode) else ToricCode(*c)
             for c in geometries]

    records = []

    for code in codes:
        for p in np.atleast_1d(probabilities):

            rate, errors, shots = logical_error_rate(
                memory_circuit(code, p, q),
                max_shots=max_shots,
                max_failures=max_errors,
                batch=batch,
                seed=seed,
            )

            records.append({
                'alpha': code.alpha,
                'delta': code.delta,
                'beta': code.beta,
                'n': code.n,
                'k': code.k,
                'd': code.d,
                'p': float(p),
                'q': float(q),
                'rate': rate,
                'errors': errors,
                'shots': shots,
                'max_shots': max_shots,
                'max_errors': max_errors,
            })

            if progress:
                print(f"alpha={code.alpha} delta={code.delta} "
                      f"beta={code.beta} p={p:.4f}: "
                      f"{errors}/{shots} = {rate:.3e}")

    return records

# ============================================================
# III - Plot the logical error rates.
# ============================================================
def plot_logical_error_rates(records, uncertainty=DEFAULT_UNCERTAINTY,
                             extreme_geometry_logical_error_rate_order=None,
                             xscale="log", yscale="log", figsize=FIGURE_SIZE,
                             dpi=RESOLUTION, save_to=None):
    """Plot the logical error rate against the physical one, one line per
    geometry.

    The uncertainty on a point is the likelihood-ratio interval of its own
    shots, shaded around the curve, so the band is not the same width
    everywhere.  A point that saw no failure at all sits on zero, which a
    logarithmic axis cannot show.

    Many geometries crowd the figure.  Ask for an extreme order instead and
    one line is drawn, taking at each physical error rate the geometry that
    fails most or least often, coloured by whichever geometry that is.

    Parameters
    ----------
    records : list of dict
        The collected points, as returned by calculate_logical_error_rates.

    uncertainty : bool, optional
        Shade the uncertainty band around every curve.  Defaults to
        DEFAULT_UNCERTAINTY.  Ignored under an extreme order, whose line
        changes geometry from point to point.

    extreme_geometry_logical_error_rate_order : {'highest', 'lowest'}, optional
        Draw one line of the extreme geometry per physical error rate rather
        than one line per geometry.  Left out, every geometry is drawn.

    xscale : {'log', 'linear'}, optional
        Scale of the physical error rate axis.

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

    order = extreme_geometry_logical_error_rate_order

    for name, scale in (("xscale", xscale), ("yscale", yscale)):
        if scale not in SCALES:
            raise ValueError(f"{name} must be one of {SCALES}, got {scale!r}.")

    if order is not None and order not in EXTREME_ORDERS:
        raise ValueError("extreme_geometry_logical_error_rate_order must be "
                         f"one of {EXTREME_ORDERS} or None, got {order!r}.")

    fig, ax = plt.subplots(figsize=figsize, dpi=dpi, layout="constrained")

    groups = group_by_geometry(records)
    colours = geometry_colours(groups)

    if order is not None:
        extreme = plot_extreme_geometry(ax, records, colours, order)
        drawn = [record for record, _ in extreme]
    else:
        drawn = records

        draw_geometry_curves(ax, groups, colours, uncertainty=uncertainty)

    ax.set_xscale(xscale)
    ax.set_yscale(yscale)

    percentage_axis(ax.xaxis, xscale, [record['p'] for record in drawn])
    percentage_axis(ax.yaxis, yscale, [record['rate'] for record in drawn])

    ax.set_title(
        f"{figure_title(records)}\n"
        f"{parameter_line(records, xscale, yscale, order)}",
        fontsize=10,
        fontweight="bold",
    )

    ax.set_xlabel(r"Physical Error Rate $p_\mathrm{phys}$")
    ax.set_ylabel("Logical Error Rate per Shot $p_L$")

    ax.grid(which='major', alpha=0.4)
    ax.grid(which='minor', alpha=0.15)

    if order is not None:
        handles = [Line2D([], [], color=colour, marker='o', markersize=4,
                          label=geometry_label(key))
                   for key, colour in colours.items()]

        if any(colour == TIE_COLOUR for _, colour in extreme):
            handles.append(Line2D([], [], color=TIE_COLOUR, marker='o',
                                  markersize=4, label="tied"))

        ax.legend(handles=handles, title="Geometry", fontsize=9)
    else:
        ax.legend(title="Geometry", fontsize=9)

    if save_to is not None:
        fig.savefig(save_to, dpi=dpi, bbox_inches="tight")

    plt.show()


def group_by_geometry(records):
    """Gather the records of each geometry, keyed by geometry_key.

    The geometries keep the order in which they first appear in the records,
    so a figure drawn from the same sweep always colours them the same way.
    """

    groups = {}

    for record in records:
        groups.setdefault(geometry_key(record), []).append(record)

    for key, points in groups.items():
        groups[key] = sorted(points, key=lambda record: record['p'])

    return groups


def geometry_colours(groups):
    """One colour per geometry, taken in turn from the default cycle."""

    return {key: f"C{index}" for index, key in enumerate(groups)}


def draw_geometry_curves(ax, groups, colours, uncertainty=DEFAULT_UNCERTAINTY):
    """Draw one line per geometry on ax, shaded with its own uncertainty.

    The band around a curve is the likelihood-ratio interval of that point's
    own shots, so it is not the same width everywhere: a point that stopped
    early on max_errors is better pinned down than one that saw few failures.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        The axes to draw on.  Its scales and labels are left alone.

    groups : dict
        The records of each geometry, as group_by_geometry returns them.

    colours : dict
        A colour per geometry key, as geometry_colours returns them.

    uncertainty : bool, optional
        Shade the uncertainty band around every curve.

    Returns
    -------
    None
    """

    for key, points in groups.items():

        points = sorted(points, key=lambda record: record['p'])

        ps = [record['p'] for record in points]
        rates = [record['rate'] for record in points]

        ax.plot(ps, rates, label=geometry_label(key), marker='o',
                markersize=4, linewidth=1.4, color=colours[key])

        if uncertainty:
            intervals = [logical_error_interval(record['errors'],
                                                record['shots'])
                         for record in points]

            ax.fill_between(
                ps,
                [low for low, _, _ in intervals],
                [high for _, _, high in intervals],
                color=colours[key], alpha=0.18, linewidth=0,
            )


def geometry_key(record):
    """The geometry and code parameters a record belongs to."""

    return (record['alpha'], record['delta'], record['beta'],
            record['n'], record['k'], record['d'])


def geometry_label(key):
    """Name a geometry by its twist parameters and its [[n, k, d]]."""

    alpha, delta, beta, n, k, d = key

    return (rf"$\alpha = {alpha}$, $\delta = {delta}$, $\beta = {beta}$"
            rf"   $[[{n}, {k}, {d}]]$")


def plot_extreme_geometry(ax, records, colours, order):
    """Draw the geometry that fails most or least often at each error rate.

    Every segment takes the colour of the geometry holding the extreme at its
    left end, so a change of colour marks where the ranking turns over.  Where
    the extreme is shared, no geometry holds it and the point is drawn in
    TIE_COLOUR: at p = 0 nothing fails, so every geometry ties at zero.

    Returns the records it drew, each with the colour it was drawn in.
    """

    pick = max if order == "highest" else min

    by_p = {}

    for record in records:
        by_p.setdefault(record['p'], []).append(record)

    points = []

    for _, group in sorted(by_p.items()):

        best = pick(group, key=lambda record: record['rate'])
        shared = sum(record['rate'] == best['rate'] for record in group) > 1

        points.append(
            (best, TIE_COLOUR if shared else colours[geometry_key(best)]))

    for (left, colour), (right, _) in zip(points, points[1:]):
        ax.plot([left['p'], right['p']], [left['rate'], right['rate']],
                color=colour, linewidth=1.4)

    for record, colour in points:
        ax.plot(record['p'], record['rate'], marker='o', markersize=4,
                color=colour)

    return points


def percentage_axis(axis, scale, values):
    """Label an error rate axis in percent.

    A log axis spanning a couple of decades is labelled inside the decade as
    well, where matplotlib would otherwise write powers of ten; over a wider
    range those labels would overlap, so the decades carry it alone.
    """

    percent = FuncFormatter(lambda rate, _: f"{100 * rate:g}%")

    axis.set_major_formatter(percent)

    if scale == "log":
        positive = [value for value in values if value > 0]
        narrow = positive and max(positive) / min(positive) < 100

        axis.set_minor_formatter(percent if narrow else NullFormatter())


def noise_description(records):
    """Name the measurement noise a sweep was run with."""

    qs = sorted({record['q'] for record in records})

    return ("noiseless circuit" if qs == [0.0]
            else rf"measurement noise $q = {100 * qs[0]:g}\%$")


def figure_title(records):
    """Name the experiment, and the measurement noise it was run with."""

    return ("Physical Error Rate vs Logical Error Rate, "
            f"{noise_description(records)}")


def parameter_line(records, xscale, yscale, order=None):
    """Spell out the sweep, the axes and the sampling budget behind the curves."""

    ps = sorted({record['p'] for record in records})
    shots = max(record['max_shots'] for record in records)
    errors = max(record['max_errors'] for record in records)

    sweep = (rf"$p_\mathrm{{phys}}$ from {100 * ps[0]:g}% "
             rf"to {100 * ps[-1]:g}% in {len(ps)} steps")

    line = (rf"{sweep}  ·  {xscale} $p_\mathrm{{phys}}$, {yscale} $p_L$  ·  "
            f"up to {shots:,} shots and {errors:,} errors per point")

    if order is not None:
        geometries = len({geometry_key(record) for record in records})
        line += f"  ·  {order} of {geometries} geometries"

    return line

# ============================================================
# IV - Run experiment.
# ============================================================
def run(probabilities=PROBABILITIES, geometries=GEOMETRIES, q=Q,
        max_shots=MAX_SHOTS, max_errors=MAX_ERRORS, batch=BATCH, seed=SEED,
        progress=False, uncertainty=DEFAULT_UNCERTAINTY,
        extreme_geometry_logical_error_rate_order=None, xscale="log",
        yscale="log", figsize=FIGURE_SIZE, dpi=RESOLUTION, save_to=None):
    """Sweep the physical error rate for several geometries, and plot the result.

    This is the slowest experiment in the package, but much less slow than the
    shot counts suggest: the points that would cost the most stop early.

    Parameters
    ----------
    probabilities : float or array of float, optional
        Values of p to sweep, each handed to memory_circuit as its data error
        probability.

    geometries : list of tuple, optional
        The lattices to compare, as (alpha, delta, beta) triples or ToricCode
        objects.

    q : float, optional
        Stabilizer measurement error probability, as memory_circuit takes it,
        shared by every point.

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

    extreme_geometry_logical_error_rate_order : {'highest', 'lowest'}, optional
        Draw one line of the extreme geometry per physical error rate rather
        than one line per geometry.  Left out, every geometry is drawn.

    xscale : {'log', 'linear'}, optional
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

    plot_logical_error_rates(
        records, uncertainty=uncertainty,
        extreme_geometry_logical_error_rate_order=(
            extreme_geometry_logical_error_rate_order),
        xscale=xscale, yscale=yscale, figsize=figsize, dpi=dpi,
        save_to=save_to)
