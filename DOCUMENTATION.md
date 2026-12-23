# Contents

* [toric\_code](#toric_code)
* [toric\_code.logical\_error\_rate](#toric_code.logical_error_rate)
  * [logical\_error\_rate](#toric_code.logical_error_rate.logical_error_rate)
* [toric\_code.experiments.logical\_error\_rate](#toric_code.experiments.logical_error_rate)
  * [calculate\_logical\_error\_rates](#toric_code.experiments.logical_error_rate.calculate_logical_error_rates)
  * [plot\_logical\_error\_rates](#toric_code.experiments.logical_error_rate.plot_logical_error_rates)
  * [group\_by\_geometry](#toric_code.experiments.logical_error_rate.group_by_geometry)
  * [geometry\_colours](#toric_code.experiments.logical_error_rate.geometry_colours)
  * [draw\_geometry\_curves](#toric_code.experiments.logical_error_rate.draw_geometry_curves)
  * [geometry\_key](#toric_code.experiments.logical_error_rate.geometry_key)
  * [geometry\_label](#toric_code.experiments.logical_error_rate.geometry_label)
  * [plot\_extreme\_geometry](#toric_code.experiments.logical_error_rate.plot_extreme_geometry)
  * [percentage\_axis](#toric_code.experiments.logical_error_rate.percentage_axis)
  * [noise\_description](#toric_code.experiments.logical_error_rate.noise_description)
  * [figure\_title](#toric_code.experiments.logical_error_rate.figure_title)
  * [parameter\_line](#toric_code.experiments.logical_error_rate.parameter_line)
  * [run](#toric_code.experiments.logical_error_rate.run)
* [toric\_code.experiments.error\_strings](#toric_code.experiments.error_strings)
  * [calculate\_error\_strings](#toric_code.experiments.error_strings.calculate_error_strings)
  * [run](#toric_code.experiments.error_strings.run)
* [toric\_code.experiments.max\_distance\_per\_geometry](#toric_code.experiments.max_distance_per_geometry)
  * [calculate\_max\_distances](#toric_code.experiments.max_distance_per_geometry.calculate_max_distances)
  * [plot\_max\_distances](#toric_code.experiments.max_distance_per_geometry.plot_max_distances)
  * [run](#toric_code.experiments.max_distance_per_geometry.run)
* [toric\_code.experiments](#toric_code.experiments)
* [toric\_code.experiments.threshold\_estimation](#toric_code.experiments.threshold_estimation)
  * [failure\_rate](#toric_code.experiments.threshold_estimation.failure_rate)
  * [interpolate\_crossing](#toric_code.experiments.threshold_estimation.interpolate_crossing)
  * [curve\_crossings](#toric_code.experiments.threshold_estimation.curve_crossings)
  * [pairwise\_crossings](#toric_code.experiments.threshold_estimation.pairwise_crossings)
  * [threshold\_band](#toric_code.experiments.threshold_estimation.threshold_band)
  * [plot\_threshold](#toric_code.experiments.threshold_estimation.plot_threshold)
  * [threshold\_line](#toric_code.experiments.threshold_estimation.threshold_line)
  * [run](#toric_code.experiments.threshold_estimation.run)
* [toric\_code.experiments.max\_distance\_geometry\_share](#toric_code.experiments.max_distance_geometry_share)
  * [calculate\_optimum\_percentages](#toric_code.experiments.max_distance_geometry_share.calculate_optimum_percentages)
  * [plot\_optimum\_percentages](#toric_code.experiments.max_distance_geometry_share.plot_optimum_percentages)
  * [run](#toric_code.experiments.max_distance_geometry_share.run)
* [toric\_code.experiments.distance\_vs\_twist](#toric_code.experiments.distance_vs_twist)
  * [calculate\_distances](#toric_code.experiments.distance_vs_twist.calculate_distances)
  * [plot\_distances](#toric_code.experiments.distance_vs_twist.plot_distances)
  * [run](#toric_code.experiments.distance_vs_twist.run)
* [toric\_code.experiments.exhaustive\_distance\_list](#toric_code.experiments.exhaustive_distance_list)
  * [calculate\_distances](#toric_code.experiments.exhaustive_distance_list.calculate_distances)
  * [plot\_distances](#toric_code.experiments.exhaustive_distance_list.plot_distances)
  * [run](#toric_code.experiments.exhaustive_distance_list.run)
* [toric\_code.experiments.noisy\_vs\_perfect\_checks](#toric_code.experiments.noisy_vs_perfect_checks)
  * [enumerate\_codes](#toric_code.experiments.noisy_vs_perfect_checks.enumerate_codes)
  * [calculate\_measurement\_noise](#toric_code.experiments.noisy_vs_perfect_checks.calculate_measurement_noise)
  * [threshold\_band](#toric_code.experiments.noisy_vs_perfect_checks.threshold_band)
  * [plot\_measurement\_noise](#toric_code.experiments.noisy_vs_perfect_checks.plot_measurement_noise)
  * [run](#toric_code.experiments.noisy_vs_perfect_checks.run)
* [toric\_code.core](#toric_code.core)
  * [ToricCode](#toric_code.core.ToricCode)
    * [vertex](#toric_code.core.ToricCode.vertex)
    * [h](#toric_code.core.ToricCode.h)
    * [v](#toric_code.core.ToricCode.v)
    * [edge](#toric_code.core.ToricCode.edge)
    * [stars\_of](#toric_code.core.ToricCode.stars_of)
    * [plaquettes\_of](#toric_code.core.ToricCode.plaquettes_of)
    * [draw](#toric_code.core.ToricCode.draw)
  * [shortest\_loop](#toric_code.core.shortest_loop)
  * [geometries](#toric_code.core.geometries)
  * [max\_twist\_distance](#toric_code.core.max_twist_distance)
  * [best\_twists](#toric_code.core.best_twists)
  * [max\_distance](#toric_code.core.max_distance)
  * [best\_parameters](#toric_code.core.best_parameters)
  * [binary\_matrix](#toric_code.core.binary_matrix)
  * [rank\_f2](#toric_code.core.rank_f2)
* [toric\_code.stim\_interface](#toric_code.stim_interface)
  * [toric\_targets](#toric_code.stim_interface.toric_targets)
  * [toric\_pauli](#toric_code.stim_interface.toric_pauli)
  * [memory\_circuit](#toric_code.stim_interface.memory_circuit)
  * [toric\_ground\_circuit](#toric_code.stim_interface.toric_ground_circuit)
  * [toric\_syndrome](#toric_code.stim_interface.toric_syndrome)

<a id="toric_code"></a>

# toric\_code

Kitaev toric code on a (possibly twisted) periodic square lattice.

The centre of the package is the :class:`ToricCode` class in
:mod:`toric_code.core`.  It owns the geometry: the vertices, the qubits on
the edges, the star and plaquette stabilizers, the logical loops, and the
binary check matrices built from them.  Everything else in the package takes
a ToricCode and does something with it:

    from toric_code import ToricCode, memory_circuit

    code = ToricCode(3)             # the [[18, 2, 3]] square torus
    code = ToricCode(4, 8, 4)       # 4 columns, 8 rows, twist 4

Experiments live in :mod:`toric_code.experiments`, one self-contained module
each, and are showcased in notebooks/getting_started.ipynb:

    from toric_code.experiments import distance_vs_twist
    distance_vs_twist.run()

Experiments are deliberately left out of this namespace and must be imported by
hand, because they pull in matplotlib.

<a id="toric_code.logical_error_rate"></a>

# toric\_code.logical\_error\_rate

<a id="toric_code.logical_error_rate.logical_error_rate"></a>

#### logical\_error\_rate

```python
def logical_error_rate(circuit,
                       max_shots=20_000,
                       max_failures=None,
                       batch=5_000,
                       seed=123)
```

Estimate the logical error rate using sampling and decoding.

Parameters
----------
circuit : stim.Circuit
    Memory circuit to simulate.
max_shots : int
    Maximum number of shots to sample.
max_failures : int or None
    Maximum number of logical failures before stopping.
    If None, sampling continues until max_shots is reached.
batch : int
    Number of shots generated per batch.
seed : int
    Random seed for reproducibility.

Returns
-------
Tuple
    Estimated logical error rate, number of errors, number of shots.

<a id="toric_code.experiments.logical_error_rate"></a>

# toric\_code.experiments.logical\_error\_rate

<a id="toric_code.experiments.logical_error_rate.calculate_logical_error_rates"></a>

#### calculate\_logical\_error\_rates

```python
def calculate_logical_error_rates(probabilities=PROBABILITIES,
                                  geometries=GEOMETRIES,
                                  q=Q,
                                  max_shots=MAX_SHOTS,
                                  max_errors=MAX_ERRORS,
                                  batch=BATCH,
                                  seed=SEED,
                                  progress=False)
```

Sample and decode a memory circuit over a grid of geometries and error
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

<a id="toric_code.experiments.logical_error_rate.plot_logical_error_rates"></a>

#### plot\_logical\_error\_rates

```python
def plot_logical_error_rates(records,
                             uncertainty=DEFAULT_UNCERTAINTY,
                             extreme_geometry_logical_error_rate_order=None,
                             xscale="log",
                             yscale="log",
                             figsize=FIGURE_SIZE,
                             dpi=RESOLUTION,
                             save_to=None)
```

Plot the logical error rate against the physical one, one line per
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

<a id="toric_code.experiments.logical_error_rate.group_by_geometry"></a>

#### group\_by\_geometry

```python
def group_by_geometry(records)
```

Gather the records of each geometry, keyed by geometry_key.

The geometries keep the order in which they first appear in the records,
so a figure drawn from the same sweep always colours them the same way.

<a id="toric_code.experiments.logical_error_rate.geometry_colours"></a>

#### geometry\_colours

```python
def geometry_colours(groups)
```

One colour per geometry, taken in turn from the default cycle.

<a id="toric_code.experiments.logical_error_rate.draw_geometry_curves"></a>

#### draw\_geometry\_curves

```python
def draw_geometry_curves(ax, groups, colours, uncertainty=DEFAULT_UNCERTAINTY)
```

Draw one line per geometry on ax, shaded with its own uncertainty.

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

<a id="toric_code.experiments.logical_error_rate.geometry_key"></a>

#### geometry\_key

```python
def geometry_key(record)
```

The geometry and code parameters a record belongs to.

<a id="toric_code.experiments.logical_error_rate.geometry_label"></a>

#### geometry\_label

```python
def geometry_label(key)
```

Name a geometry by its twist parameters and its [[n, k, d]].

<a id="toric_code.experiments.logical_error_rate.plot_extreme_geometry"></a>

#### plot\_extreme\_geometry

```python
def plot_extreme_geometry(ax, records, colours, order)
```

Draw the geometry that fails most or least often at each error rate.

Every segment takes the colour of the geometry holding the extreme at its
left end, so a change of colour marks where the ranking turns over.  Where
the extreme is shared, no geometry holds it and the point is drawn in
TIE_COLOUR: at p = 0 nothing fails, so every geometry ties at zero.

Returns the records it drew, each with the colour it was drawn in.

<a id="toric_code.experiments.logical_error_rate.percentage_axis"></a>

#### percentage\_axis

```python
def percentage_axis(axis, scale, values)
```

Label an error rate axis in percent.

A log axis spanning a couple of decades is labelled inside the decade as
well, where matplotlib would otherwise write powers of ten; over a wider
range those labels would overlap, so the decades carry it alone.

<a id="toric_code.experiments.logical_error_rate.noise_description"></a>

#### noise\_description

```python
def noise_description(records)
```

Name the measurement noise a sweep was run with.

<a id="toric_code.experiments.logical_error_rate.figure_title"></a>

#### figure\_title

```python
def figure_title(records)
```

Name the experiment, and the measurement noise it was run with.

<a id="toric_code.experiments.logical_error_rate.parameter_line"></a>

#### parameter\_line

```python
def parameter_line(records, xscale, yscale, order=None)
```

Spell out the sweep, the axes and the sampling budget behind the curves.

<a id="toric_code.experiments.logical_error_rate.run"></a>

#### run

```python
def run(probabilities=PROBABILITIES,
        geometries=GEOMETRIES,
        q=Q,
        max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS,
        batch=BATCH,
        seed=SEED,
        progress=False,
        uncertainty=DEFAULT_UNCERTAINTY,
        extreme_geometry_logical_error_rate_order=None,
        xscale="log",
        yscale="log",
        figsize=FIGURE_SIZE,
        dpi=RESOLUTION,
        save_to=None)
```

Sweep the physical error rate for several geometries, and plot the result.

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

<a id="toric_code.experiments.error_strings"></a>

# toric\_code.experiments.error\_strings

<a id="toric_code.experiments.error_strings.calculate_error_strings"></a>

#### calculate\_error\_strings

```python
def calculate_error_strings()
```

Apply an open and a closed X string, and read off what each one does.

The open string is corrected twice over: once along the path the error
actually took, and once along the shorter path that closes the loop the
other way around the torus.  Both restore every stabilizer; only one
leaves the logical operators alone.  The closed string is left
uncorrected, because there is nothing in its syndrome to correct.

Returns
-------
code : ToricCode
    The lattice everything is measured on.

open_string : dict
    ``edges``, the qubits the X errors sit on; ``syndrome``, the
    positions of the magnetic fluxes; and ``recoveries``, a list of
    ``(label, checks_ok, logical_z)`` for each correction tried.

closed_string : dict
    ``edges`` and ``syndrome`` as above, and ``logical_z``, the
    expectation of each logical Z with no correction applied.

<a id="toric_code.experiments.error_strings.run"></a>

#### run

```python
def run()
```

Apply an open and a closed X string and report what each one did.

<a id="toric_code.experiments.max_distance_per_geometry"></a>

# toric\_code.experiments.max\_distance\_per\_geometry

<a id="toric_code.experiments.max_distance_per_geometry.calculate_max_distances"></a>

#### calculate\_max\_distances

```python
def calculate_max_distances(max_physical_qubits)
```

Calculate the largest reachable distance for every code size up to a bound.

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

<a id="toric_code.experiments.max_distance_per_geometry.plot_max_distances"></a>

#### plot\_max\_distances

```python
def plot_max_distances(sizes,
                       distances,
                       figsize=FIGURE_SIZE,
                       dpi=RESOLUTION,
                       save_to=None)
```

Plot the largest reachable distance against the number of physical qubits.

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

<a id="toric_code.experiments.max_distance_per_geometry.run"></a>

#### run

```python
def run(max_physical_qubits=MAX_PHYSICAL_QUBITS,
        figsize=FIGURE_SIZE,
        dpi=RESOLUTION,
        save_to=None)
```

Sweep the number of physical qubits and plot the best distance each reaches.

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

<a id="toric_code.experiments"></a>

# toric\_code.experiments

Experiments on the toric code.

Each module here is one self-contained experiment: it owns its parameters,
computes its data, and draws its figure.  Nothing is executed on import, so an
experiment is run by calling its ``run()``. Every experiment produces a figure 
of its own, using `matplotlib` internally. 

### Example
``
    from toric_code.experiments import distance_vs_twist

    distance_vs_twist.run() # default parameters
    distance_vs_twist.run(geometries=[(3, 9)], betas=range(5)) # custom parameters
``

### List of experiments
    - distance_vs_twist
    - error_strings
    - exhaustive_distance_list
    - logical_error_rate
    - max_distance_geometry_share
    - max_distance_per_geometry
    - noisy_vs_perfect_checks
    - threshold_estimation

<a id="toric_code.experiments.threshold_estimation"></a>

# toric\_code.experiments.threshold\_estimation

<a id="toric_code.experiments.threshold_estimation.failure_rate"></a>

#### failure\_rate

```python
def failure_rate(record)
```

The logical error rate of a point, floored at one failure in its shots.

A point that saw no failure at all sits on zero, which says only that the
rate is below what its shots could resolve.  One failure in those shots is
the closest honest stand-in, and keeps the point on a logarithmic axis.

<a id="toric_code.experiments.threshold_estimation.interpolate_crossing"></a>

#### interpolate\_crossing

```python
def interpolate_crossing(p0, gap0, p1, gap1)
```

Where between two sampled error rates the gap changes sign.

The gap is a log ratio, so it is interpolated against log p where both
ends are positive, and against p itself when the sweep starts at p = 0.

<a id="toric_code.experiments.threshold_estimation.curve_crossings"></a>

#### curve\_crossings

```python
def curve_crossings(small, large)
```

The error rates at which the smaller code overtakes the larger one.

Both arguments map a physical error rate to a logical one.  The gap
log(large) - log(small) is negative while distance is still paying for
itself, and turns positive once the larger code fails more often than the
smaller one; each upward sign change is one crossing.  A pair can cross
more than once if the two curves are close and the sampling is noisy, so
every crossing is kept rather than only the first.

<a id="toric_code.experiments.threshold_estimation.pairwise_crossings"></a>

#### pairwise\_crossings

```python
def pairwise_crossings(records)
```

Every crossing between two geometries of different distance.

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

<a id="toric_code.experiments.threshold_estimation.threshold_band"></a>

#### threshold\_band

```python
def threshold_band(records)
```

The lowest and highest pairwise crossing, as an interval in p.

This is the estimate itself: below the lower end every pair of codes still
rewards distance, above the upper end none of them does, and in between
the family is changing its mind.  Returns None when nothing crosses in the
sampled range, which usually means the sweep stopped short of the
threshold on one side or the other.

<a id="toric_code.experiments.threshold_estimation.plot_threshold"></a>

#### plot\_threshold

```python
def plot_threshold(records,
                   uncertainty=DEFAULT_UNCERTAINTY,
                   xscale="linear",
                   yscale="log",
                   figsize=FIGURE_SIZE,
                   dpi=RESOLUTION,
                   save_to=None)
```

Plot one curve per geometry, with the threshold region shaded on the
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

<a id="toric_code.experiments.threshold_estimation.threshold_line"></a>

#### threshold\_line

```python
def threshold_line(records, crossings, band)
```

Spell out the estimate, and how many pairs of codes it rests on.

<a id="toric_code.experiments.threshold_estimation.run"></a>

#### run

```python
def run(probabilities=PROBABILITIES,
        geometries=GEOMETRIES,
        q=Q,
        max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS,
        batch=BATCH,
        seed=SEED,
        progress=False,
        uncertainty=DEFAULT_UNCERTAINTY,
        xscale="linear",
        yscale="log",
        figsize=FIGURE_SIZE,
        dpi=RESOLUTION,
        save_to=None)
```

Estimate the threshold of a family of codes from where their curves cross.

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

<a id="toric_code.experiments.max_distance_geometry_share"></a>

# toric\_code.experiments.max\_distance\_geometry\_share

<a id="toric_code.experiments.max_distance_geometry_share.calculate_optimum_percentages"></a>

#### calculate\_optimum\_percentages

```python
def calculate_optimum_percentages(max_physical_qubits)
```

What share of the geometries reach the largest distance, for every code size.

The best distance is almost never reached by a single choice of
(alpha, delta, beta): several geometries, and several twists of each, tie
for it.  This measures how many do, as a percentage of all the choices
that size allows, which is one twist for every divisor pair of n / 2.

Parameters
----------
max_physical_qubits : int
    Largest number of physical qubits to look at.

Returns
-------
sizes : list of int
    The even numbers of physical qubits, from 2 upwards.

percentages : list of float
    The share of all (alpha, delta, beta) on that size which reach the
    largest distance, from 0 to 100.

distances : list of int
    That largest distance, kept so the sizes reaching the square root
    exactly can be picked out.

<a id="toric_code.experiments.max_distance_geometry_share.plot_optimum_percentages"></a>

#### plot\_optimum\_percentages

```python
def plot_optimum_percentages(sizes,
                             percentages,
                             distances,
                             figsize=FIGURE_SIZE,
                             dpi=RESOLUTION,
                             save_to=None)
```

Plot the share of geometries tying for the best distance, against the code size.

The share falls away steadily: the bigger the code, the more choices there
are and the rarer the best one is among them.  The vertical axis is
logarithmic, since the share spans three orders of magnitude.  The sizes
whose best distance is exactly the square root of n are marked separately.

Parameters
----------
sizes : list of int
    Numbers of physical qubits, as returned by
    calculate_optimum_percentages.

percentages : list of float
    The share of geometries reaching the largest distance on each size.

distances : list of int
    The largest distance on each size.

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

<a id="toric_code.experiments.max_distance_geometry_share.run"></a>

#### run

```python
def run(max_physical_qubits=MAX_PHYSICAL_QUBITS,
        figsize=FIGURE_SIZE,
        dpi=RESOLUTION,
        save_to=None)
```

Measure the share of geometries reaching the best distance, and plot it.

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

<a id="toric_code.experiments.distance_vs_twist"></a>

# toric\_code.experiments.distance\_vs\_twist

<a id="toric_code.experiments.distance_vs_twist.calculate_distances"></a>

#### calculate\_distances

```python
def calculate_distances(geometries, betas)
```

Calculate the shortest cycle length for each geometry and twist.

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

<a id="toric_code.experiments.distance_vs_twist.plot_distances"></a>

#### plot\_distances

```python
def plot_distances(geometries,
                   betas,
                   distances,
                   figsize=FIGURE_SIZE,
                   dpi=RESOLUTION,
                   save_to=None)
```

Plot the shortest cycle length for different lattice geometries.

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

<a id="toric_code.experiments.distance_vs_twist.run"></a>

#### run

```python
def run(geometries=GEOMETRIES,
        betas=BETAS,
        figsize=FIGURE_SIZE,
        dpi=RESOLUTION,
        save_to=None)
```

Calculate the distances and plot them.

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

<a id="toric_code.experiments.exhaustive_distance_list"></a>

# toric\_code.experiments.exhaustive\_distance\_list

<a id="toric_code.experiments.exhaustive_distance_list.calculate_distances"></a>

#### calculate\_distances

```python
def calculate_distances(physical_qubits)
```

Calculate the distance of every code built on a fixed number of qubits.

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

<a id="toric_code.experiments.exhaustive_distance_list.plot_distances"></a>

#### plot\_distances

```python
def plot_distances(lattices,
                   grid,
                   optima,
                   physical_qubits,
                   figsize=FIGURE_SIZE,
                   dpi=RESOLUTION,
                   save_to=None)
```

Plot the distances as a heatmap, marking the parameters that do best.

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

<a id="toric_code.experiments.exhaustive_distance_list.run"></a>

#### run

```python
def run(physical_qubits=PHYSICAL_QUBITS,
        figsize=FIGURE_SIZE,
        dpi=RESOLUTION,
        save_to=None)
```

Calculate the distances, plot them, and report the best parameters.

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

<a id="toric_code.experiments.noisy_vs_perfect_checks"></a>

# toric\_code.experiments.noisy\_vs\_perfect\_checks

<a id="toric_code.experiments.noisy_vs_perfect_checks.enumerate_codes"></a>

#### enumerate\_codes

```python
def enumerate_codes(qubit_budget=QUBIT_BUDGET, distances=DISTANCES)
```

Every lattice on a fixed number of qubits, keeping only the given
distances.

<a id="toric_code.experiments.noisy_vs_perfect_checks.calculate_measurement_noise"></a>

#### calculate\_measurement\_noise

```python
def calculate_measurement_noise(qubit_budget=QUBIT_BUDGET,
                                distances=DISTANCES,
                                probabilities=PROBABILITIES,
                                max_shots=MAX_SHOTS,
                                max_errors=MAX_ERRORS,
                                workers=WORKERS,
                                progress=False,
                                codes=None)
```

Store every lattice for d rounds, once with perfect checks and once with
q = p.

Pass codes, as ToricCode objects or (alpha, delta, beta) triples, to run
a chosen handful of lattices instead of the enumeration; the budget and
the distance filter then say nothing.

<a id="toric_code.experiments.noisy_vs_perfect_checks.threshold_band"></a>

#### threshold\_band

```python
def threshold_band(stats, checks)
```

First and last crossing between the two distances, over all lattices.

One lattice against another gives one threshold; a family of them gives a
spread, because two lattices of the same distance do not fail alike.  A
crossing is where the gap log(large) - log(small) turns from negative to
positive: the larger distance has stopped paying.  Returns None if
nothing crosses.

<a id="toric_code.experiments.noisy_vs_perfect_checks.plot_measurement_noise"></a>

#### plot\_measurement\_noise

```python
def plot_measurement_noise(stats,
                           uncertainty=False,
                           figsize=FIGURE_SIZE,
                           dpi=RESOLUTION,
                           save_to=None)
```

Draw both check models on shared axes, one line per lattice, coloured by
distance.

<a id="toric_code.experiments.noisy_vs_perfect_checks.run"></a>

#### run

```python
def run(qubit_budget=QUBIT_BUDGET,
        distances=DISTANCES,
        probabilities=PROBABILITIES,
        max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS,
        workers=WORKERS,
        progress=False,
        uncertainty=True,
        figsize=FIGURE_SIZE,
        dpi=RESOLUTION,
        save_to=None,
        codes=None)
```

Sweep the error rate for both check models and plot the result.

codes names the lattices to run, as ToricCode objects or
(alpha, delta, beta) triples; left out, every lattice on the qubit budget
with one of the wanted distances is run.

<a id="toric_code.core"></a>

# toric\_code.core

<a id="toric_code.core.ToricCode"></a>

## ToricCode Objects

```python
class ToricCode()
```

Kitaev toric code on a (possibly twisted) periodic square lattice.

The lattice is alpha columns by delta rows of vertices, glued like this:
  top <-> bottom: straight,  (x, y) ~ (x, y + delta)
  right -> left:  shifted,   (x, y) ~ (x + alpha, y + beta)
                  walking off the right edge brings you back on the left, beta rows lower.
beta = 0 is the ordinary alpha x delta torus. ToricCode(L) is the usual L x L one.

Qubits live on edges. Vertex (i, j) has index i * delta + j and owns two edges:
  h(i, j): horizontal, (i, j) -> (i+1, j)   qubits 0, ..., N-1
  v(i, j): vertical,   (i, j) -> (i, j+1)   qubits N, ..., 2N-1      (N = alpha * delta)
Star k and plaquette k both belong to vertex k:
  the star is the 4 edges touching it, the plaquette has it as its bottom-left corner.

<a id="toric_code.core.ToricCode.vertex"></a>

#### vertex

```python
def vertex(x, y)
```

Any point (x, y) of the plane -> index of the vertex it is glued to.

<a id="toric_code.core.ToricCode.h"></a>

#### h

```python
def h(x, y)
```

Qubit on the edge going right from vertex (x, y).

<a id="toric_code.core.ToricCode.v"></a>

#### v

```python
def v(x, y)
```

Qubit on the edge going up from vertex (x, y).

<a id="toric_code.core.ToricCode.edge"></a>

#### edge

```python
def edge(q)
```

Qubit q -> ('h' or 'v', i, j).

<a id="toric_code.core.ToricCode.stars_of"></a>

#### stars\_of

```python
def stars_of(q)
```

Returns the 2 star checks containing qubit with index q (its two endpoints).

<a id="toric_code.core.ToricCode.plaquettes_of"></a>

#### plaquettes\_of

```python
def plaquettes_of(q)
```

Returns the 2 plaquette checks containing qubit with index q (the squares on either side).

<a id="toric_code.core.ToricCode.draw"></a>

#### draw

```python
def draw()
```

Print the lattice with each qubit number on its edge.

<a id="toric_code.core.shortest_loop"></a>

#### shortest\_loop

```python
def shortest_loop(alpha, delta, beta)
```

Length of the shortest loop around the torus = code distance.

A loop around the torus has displacement m*(alpha, beta) + k*(0, delta), not both zero.
On a square grid a displacement (x, y) takes at least |x| + |y| edges, and a staircase achieves it.

Takes the parameters rather than a ToricCode, so it also answers for the
degenerate geometries that ToricCode refuses to build (distance 1).

<a id="toric_code.core.geometries"></a>

#### geometries

```python
def geometries(n)
```

The (alpha, delta) pairs of a code on n physical qubits.

Every vertex owns two edges, so n = 2 * alpha * delta and the geometries
are the divisor pairs of n / 2.

<a id="toric_code.core.max_twist_distance"></a>

#### max\_twist\_distance

```python
def max_twist_distance(alpha, delta)
```

Largest distance an alpha x delta torus reaches over all twists.

<a id="toric_code.core.best_twists"></a>

#### best\_twists

```python
def best_twists(alpha, delta)
```

The twists that reach max_twist_distance(alpha, delta).

Mirror twists always come in pairs: beta and delta - beta give the same
distance, so this list is symmetric about delta / 2.

<a id="toric_code.core.max_distance"></a>

#### max\_distance

```python
def max_distance(n)
```

Largest distance reachable with n physical qubits.

<a id="toric_code.core.best_parameters"></a>

#### best\_parameters

```python
def best_parameters(n)
```

The (alpha, delta, beta) triples that reach max_distance(n).

Beware that the maximum is often reached only by degenerate geometries:
alpha = 1 is a single column of vertices, which is no longer a 2D code.
Filter the result, or the output of geometries, if that matters.

<a id="toric_code.core.binary_matrix"></a>

#### binary\_matrix

```python
def binary_matrix(supports, n)
```

Convert operator supports into a binary check matrix matrix.

Each row represents one operator and each column represents one edge.
An edge appearing twice in a support cancels modulo 2.

### Example 
The support of an operator is the set of qubits it acts on non-trivially. 
Consider Z_0IIIZ_4Z_5I has support {0, 4, 5}

<a id="toric_code.core.rank_f2"></a>

#### rank\_f2

```python
def rank_f2(matrix)
```

Calculate the rank of a matrix over the binary field GF(2).

<a id="toric_code.stim_interface"></a>

# toric\_code.stim\_interface

<a id="toric_code.stim_interface.toric_targets"></a>

#### toric\_targets

```python
def toric_targets(axis, edges)
```

Convert edge indices into Stim targets for a multi-qubit Pauli product.

Parameters
----------
axis : str
    Pauli operator, either "X" or "Z".
edges : list of int
    Edge indices on which the Pauli operator acts.

Returns
-------
list
    List of Stim targets representing the multi-qubit Pauli product.

<a id="toric_code.stim_interface.toric_pauli"></a>

#### toric\_pauli

```python
def toric_pauli(code, axis, edges)
```

Convert an operator support into a Stim Pauli string.

Parameters
----------
code : ToricCode
    The code providing the total number of qubits.
axis : str
    Pauli operator, either "X" or "Z".
edges : list of int
    Edge indices on which the Pauli operator acts.

Returns
-------
stim.PauliString
    Pauli string of length n, with the specified operator acting
    on the selected edges and identity operators elsewhere.

<a id="toric_code.stim_interface.memory_circuit"></a>

#### memory\_circuit

```python
def memory_circuit(code, p, q=0.0, rounds=1)
```

Construct a memory circuit for the toric code.

Parameters
----------
code : ToricCode
    The code providing the stabilizers and logical operators.
p : float
    Probability of a physical Z error.
q : float
    Probability of a stabilizer measurement error.
rounds : int
    Number of stabilizer measurement rounds.

Returns
-------
stim.Circuit
    Constructed memory circuit.

<a id="toric_code.stim_interface.toric_ground_circuit"></a>

#### toric\_ground\_circuit

```python
def toric_ground_circuit(code, initial_state)
```

Prepare a toric-code logical ground state using stabilizer measurements
and measurement-based feedback.

Parameters
----------
code : ToricCode
    The code providing the lattice geometry and operator supports.
initial_state : str
    Initial physical qubit state, either "0" or "+".

Returns
-------
stim.Circuit
    Circuit preparing the toric-code ground state.

<a id="toric_code.stim_interface.toric_syndrome"></a>

#### toric\_syndrome

```python
def toric_syndrome(simulator, checks, code)
```

Identify the positions of defects in the toric-code lattice.

Parameters
----------
simulator : stim.TableauSimulator
    Simulator containing the quantum state.
checks : list
    Stabilizer observables to be measured.
code : ToricCode
    The code providing the lattice geometry.

Returns
-------
list of tuple
    Positions of stabilizers with eigenvalue -1.

