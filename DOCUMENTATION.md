# Contents

* [toric\_code](#toric_code)
* [toric\_code.logical\_error\_rate](#toric_code.logical_error_rate)
  * [logical\_error\_rate](#toric_code.logical_error_rate.logical_error_rate)
* [toric\_code.experiments.logical\_error\_rate](#toric_code.experiments.logical_error_rate)
  * [calculate\_logical\_error\_rates](#toric_code.experiments.logical_error_rate.calculate_logical_error_rates)
  * [check\_noise](#toric_code.experiments.logical_error_rate.check_noise)
  * [round\_count](#toric_code.experiments.logical_error_rate.round_count)
  * [plot\_logical\_error\_rates](#toric_code.experiments.logical_error_rate.plot_logical_error_rates)
  * [group\_by\_geometry](#toric_code.experiments.logical_error_rate.group_by_geometry)
  * [geometry\_colours](#toric_code.experiments.logical_error_rate.geometry_colours)
  * [draw\_geometry\_curves](#toric_code.experiments.logical_error_rate.draw_geometry_curves)
  * [geometry\_key](#toric_code.experiments.logical_error_rate.geometry_key)
  * [geometry\_label](#toric_code.experiments.logical_error_rate.geometry_label)
  * [plot\_extreme\_geometry](#toric_code.experiments.logical_error_rate.plot_extreme_geometry)
  * [percentage\_axis](#toric_code.experiments.logical_error_rate.percentage_axis)
  * [round\_description](#toric_code.experiments.logical_error_rate.round_description)
  * [check\_description](#toric_code.experiments.logical_error_rate.check_description)
  * [circuit\_description](#toric_code.experiments.logical_error_rate.circuit_description)
  * [figure\_title](#toric_code.experiments.logical_error_rate.figure_title)
  * [parameter\_line](#toric_code.experiments.logical_error_rate.parameter_line)
  * [run](#toric_code.experiments.logical_error_rate.run)
* [toric\_code.experiments.error\_strings](#toric_code.experiments.error_strings)
  * [calculate\_error\_strings](#toric_code.experiments.error_strings.calculate_error_strings)
  * [run](#toric_code.experiments.error_strings.run)
* [toric\_code.experiments.noisy\_vs\_clean\_checks\_per\_code](#toric_code.experiments.noisy_vs_clean_checks_per_code)
  * [SYNDROME\_EXTRACTION\_ROUNDS](#toric_code.experiments.noisy_vs_clean_checks_per_code.SYNDROME_EXTRACTION_ROUNDS)
  * [calculate\_failure\_by\_round](#toric_code.experiments.noisy_vs_clean_checks_per_code.calculate_failure_by_round)
  * [check\_label](#toric_code.experiments.noisy_vs_clean_checks_per_code.check_label)
  * [failure\_line](#toric_code.experiments.noisy_vs_clean_checks_per_code.failure_line)
  * [parameter\_line](#toric_code.experiments.noisy_vs_clean_checks_per_code.parameter_line)
  * [plot\_failure\_by\_round](#toric_code.experiments.noisy_vs_clean_checks_per_code.plot_failure_by_round)
  * [run](#toric_code.experiments.noisy_vs_clean_checks_per_code.run)
* [toric\_code.experiments.max\_distance\_per\_geometry](#toric_code.experiments.max_distance_per_geometry)
  * [calculate\_max\_distances](#toric_code.experiments.max_distance_per_geometry.calculate_max_distances)
  * [plot\_max\_distances](#toric_code.experiments.max_distance_per_geometry.plot_max_distances)
  * [run](#toric_code.experiments.max_distance_per_geometry.run)
* [toric\_code.experiments.comparing\_decoder](#toric_code.experiments.comparing_decoder)
* [toric\_code.experiments](#toric_code.experiments)
* [toric\_code.experiments.exhaustive\_logical\_error\_rate](#toric_code.experiments.exhaustive_logical_error_rate)
  * [ERROR\_RATE](#toric_code.experiments.exhaustive_logical_error_rate.ERROR_RATE)
  * [CHECK\_ERROR\_RATE](#toric_code.experiments.exhaustive_logical_error_rate.CHECK_ERROR_RATE)
  * [ROUNDS](#toric_code.experiments.exhaustive_logical_error_rate.ROUNDS)
  * [calculate\_error\_rates](#toric_code.experiments.exhaustive_logical_error_rate.calculate_error_rates)
  * [best\_cell](#toric_code.experiments.exhaustive_logical_error_rate.best_cell)
  * [title\_lines](#toric_code.experiments.exhaustive_logical_error_rate.title_lines)
  * [plot\_error\_rates](#toric_code.experiments.exhaustive_logical_error_rate.plot_error_rates)
  * [run](#toric_code.experiments.exhaustive_logical_error_rate.run)
* [toric\_code.experiments.threshold\_estimation](#toric_code.experiments.threshold_estimation)
  * [failure\_rate](#toric_code.experiments.threshold_estimation.failure_rate)
  * [interpolate\_crossing](#toric_code.experiments.threshold_estimation.interpolate_crossing)
  * [curve\_crossing](#toric_code.experiments.threshold_estimation.curve_crossing)
  * [pairwise\_crossings](#toric_code.experiments.threshold_estimation.pairwise_crossings)
  * [threshold\_band](#toric_code.experiments.threshold_estimation.threshold_band)
  * [draw\_threshold\_band](#toric_code.experiments.threshold_estimation.draw_threshold_band)
  * [band\_text](#toric_code.experiments.threshold_estimation.band_text)
  * [band\_patch](#toric_code.experiments.threshold_estimation.band_patch)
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

### Example
    from toric_code import ToricCode, memory_circuit

    code = ToricCode(3)             # the [[18, 2, 3]] square torus
    code = ToricCode(4, 8, 4)       # 4 columns, 8 rows, twist 4

Experiments must be imported by hand, because they pull in matplotlib:

    from toric_code.experiments import distance_vs_twist
    distance_vs_twist.run()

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
    Maximum number of logical failures before stopping, or None for no limit.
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
                                  rounds=ROUNDS,
                                  max_shots=MAX_SHOTS,
                                  max_errors=MAX_ERRORS,
                                  batch=BATCH,
                                  seed=SEED,
                                  progress=False)
```

Sample and decode a memory circuit for every geometry and error rate.

Parameters
----------
probabilities : float or array of float, optional
    Physical error rates to sweep.

geometries : list of tuple, optional
    The lattices to compare, as (alpha, delta, beta) triples or ToricCode
    objects.

q : float or 'p', optional
    Probability of a measurement error, or 'p' to match the data error.

rounds : int or 'd', optional
    Rounds of syndrome extraction, or 'd' to use each code's distance.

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

Returns
-------
list of dict
    The geometry, circuit, counts and sampling budget of each point.

<a id="toric_code.experiments.logical_error_rate.check_noise"></a>

#### check\_noise

```python
def check_noise(q, p)
```

The measurement error probability of one point, where "p" means equal to the data error.

<a id="toric_code.experiments.logical_error_rate.round_count"></a>

#### round\_count

```python
def round_count(rounds, code)
```

The number of rounds for one code, where "d" means its distance.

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

Plot the logical error rate against the physical one, one line per geometry.

Parameters
----------
records : list of dict
    The collected points, as returned by calculate_logical_error_rates.

uncertainty : bool, optional
    Shade the uncertainty band around every curve, unless an extreme order
    is given.

extreme_geometry_logical_error_rate_order : {'highest', 'lowest'}, optional
    Draw only the geometry that fails most or least at each error rate.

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

Returns
-------
None
    Displays the plot, and saves it if save_to was given.

<a id="toric_code.experiments.logical_error_rate.group_by_geometry"></a>

#### group\_by\_geometry

```python
def group_by_geometry(records)
```

Gather the records of each geometry, in the order the geometries first appear.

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

Parameters
----------
ax : matplotlib.axes.Axes
    The axes to draw on.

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

Draw the geometry that fails most or least at each error rate, and return
the records drawn with their colours.

<a id="toric_code.experiments.logical_error_rate.percentage_axis"></a>

#### percentage\_axis

```python
def percentage_axis(axis, scale, values)
```

Label an error rate axis in percent, inside the decades too if the range is narrow.

<a id="toric_code.experiments.logical_error_rate.round_description"></a>

#### round\_description

```python
def round_description(records)
```

Say how long the codes were stored for.

<a id="toric_code.experiments.logical_error_rate.check_description"></a>

#### check\_description

```python
def check_description(records)
```

Say how far the checks were trusted.

<a id="toric_code.experiments.logical_error_rate.circuit_description"></a>

#### circuit\_description

```python
def circuit_description(records)
```

Name the circuit a set of points was sampled from.

<a id="toric_code.experiments.logical_error_rate.figure_title"></a>

#### figure\_title

```python
def figure_title(records)
```

Name the experiment, and the circuit every curve was sampled from.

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

Parameters
----------
probabilities : float or array of float, optional
    Physical error rates to sweep.

geometries : list of tuple, optional
    The lattices to compare, as (alpha, delta, beta) triples or ToricCode
    objects.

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
    Draw only the geometry that fails most or least at each error rate.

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

Returns
-------
code : ToricCode
    The lattice everything is measured on.

open_string : dict
    The error ``edges``, the flux positions in ``syndrome``, and the
    ``recoveries`` as ``(label, checks_ok, logical_z)`` tuples.

closed_string : dict
    ``edges`` and ``syndrome`` as above, and the uncorrected ``logical_z``
    expectations.

<a id="toric_code.experiments.error_strings.run"></a>

#### run

```python
def run()
```

Apply an open and a closed X string and report what each one did.

<a id="toric_code.experiments.noisy_vs_clean_checks_per_code"></a>

# toric\_code.experiments.noisy\_vs\_clean\_checks\_per\_code

<a id="toric_code.experiments.noisy_vs_clean_checks_per_code.SYNDROME_EXTRACTION_ROUNDS"></a>

#### SYNDROME\_EXTRACTION\_ROUNDS

an int, or "d" for the distance

<a id="toric_code.experiments.noisy_vs_clean_checks_per_code.calculate_failure_by_round"></a>

#### calculate\_failure\_by\_round

```python
def calculate_failure_by_round(
        geometry=GEOMETRY,
        p=ERROR_RATE,
        max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS,
        batch=BATCH,
        seed=SEED,
        progress=False,
        syndrome_extraction_rounds=SYNDROME_EXTRACTION_ROUNDS)
```

Sample one code for a growing number of rounds, with perfect and with noisy checks.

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

<a id="toric_code.experiments.noisy_vs_clean_checks_per_code.check_label"></a>

#### check\_label

```python
def check_label(checks, p)
```

Name a check model for the legend, with the q it was run at.

<a id="toric_code.experiments.noisy_vs_clean_checks_per_code.failure_line"></a>

#### failure\_line

```python
def failure_line(code, curves)
```

State the whole-experiment failure the task asks to report.

Returns
-------
str
    The failure of each model after the last round, and the factor between them.

<a id="toric_code.experiments.noisy_vs_clean_checks_per_code.parameter_line"></a>

#### parameter\_line

```python
def parameter_line(code, curves)
```

Describe the sampling budget the curves were drawn from.

<a id="toric_code.experiments.noisy_vs_clean_checks_per_code.plot_failure_by_round"></a>

#### plot\_failure\_by\_round

```python
def plot_failure_by_round(code,
                          p,
                          curves,
                          uncertainty=DEFAULT_UNCERTAINTY,
                          yscale="linear",
                          figsize=FIGURE_SIZE,
                          dpi=RESOLUTION,
                          save_to=None)
```

Plot the logical error rate against the number of rounds, one curve per check model.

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

Returns
-------
None
    Displays the figure.

<a id="toric_code.experiments.noisy_vs_clean_checks_per_code.run"></a>

#### run

```python
def run(geometry=GEOMETRY,
        p=ERROR_RATE,
        max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS,
        batch=BATCH,
        seed=SEED,
        progress=False,
        uncertainty=DEFAULT_UNCERTAINTY,
        yscale="linear",
        figsize=FIGURE_SIZE,
        dpi=RESOLUTION,
        save_to=None,
        syndrome_extraction_rounds=SYNDROME_EXTRACTION_ROUNDS)
```

Plot how one code fails over more rounds, with perfect and with noisy checks.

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

<a id="toric_code.experiments.max_distance_per_geometry"></a>

# toric\_code.experiments.max\_distance\_per\_geometry

<a id="toric_code.experiments.max_distance_per_geometry.calculate_max_distances"></a>

#### calculate\_max\_distances

```python
def calculate_max_distances(max_physical_qubits)
```

Calculate the largest reachable distance for every code size up to a bound.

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

Parameters
----------
sizes : list of int
    Numbers of physical qubits, as returned by calculate_max_distances.

distances : list of int
    The largest distance reachable on each size.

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
    Largest number of physical qubits to look at.

figsize : tuple of float, optional
    Width and height of the figure in inches.

dpi : int, optional
    Resolution in dots per inch.

save_to : str or pathlib.Path, optional
    Where to write the figure.

<a id="toric_code.experiments.comparing_decoder"></a>

# toric\_code.experiments.comparing\_decoder

<a id="toric_code.experiments"></a>

# toric\_code.experiments

Experiments on the toric code, each run by calling its ``run()``.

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
    - exhaustive_logical_error_rate
    - logical_error_rate
    - max_distance_geometry_share
    - max_distance_per_geometry
    - noisy_vs_clean_checks_per_code
    - threshold_estimation

<a id="toric_code.experiments.exhaustive_logical_error_rate"></a>

# toric\_code.experiments.exhaustive\_logical\_error\_rate

<a id="toric_code.experiments.exhaustive_logical_error_rate.ERROR_RATE"></a>

#### ERROR\_RATE

p, the data error

<a id="toric_code.experiments.exhaustive_logical_error_rate.CHECK_ERROR_RATE"></a>

#### CHECK\_ERROR\_RATE

q: a number, or "p" to follow p

<a id="toric_code.experiments.exhaustive_logical_error_rate.ROUNDS"></a>

#### ROUNDS

an int, or "d" for the distance

<a id="toric_code.experiments.exhaustive_logical_error_rate.calculate_error_rates"></a>

#### calculate\_error\_rates

```python
def calculate_error_rates(physical_qubits=PHYSICAL_QUBITS,
                          p=ERROR_RATE,
                          q=CHECK_ERROR_RATE,
                          rounds=ROUNDS,
                          max_shots=MAX_SHOTS,
                          max_errors=MAX_ERRORS,
                          batch=BATCH,
                          seed=SEED,
                          progress=False)
```

Sample every code on a fixed number of qubits through the same circuit.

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

<a id="toric_code.experiments.exhaustive_logical_error_rate.best_cell"></a>

#### best\_cell

```python
def best_cell(cells)
```

The cell with the lowest logical error rate.

Parameters
----------
cells : list of dict
    The sampled cells, as calculate_error_rates returns them.

Returns
-------
dict or None
    The best cell, or None if there were none.

<a id="toric_code.experiments.exhaustive_logical_error_rate.title_lines"></a>

#### title\_lines

```python
def title_lines(physical_qubits, cells)
```

The figure's title: the qubit count, then the circuit settings.

<a id="toric_code.experiments.exhaustive_logical_error_rate.plot_error_rates"></a>

#### plot\_error\_rates

```python
def plot_error_rates(lattices,
                     grid,
                     physical_qubits,
                     cells,
                     figsize=FIGURE_SIZE,
                     dpi=RESOLUTION,
                     save_to=None)
```

Plot the logical error rates as a heatmap, marking the best code.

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

<a id="toric_code.experiments.exhaustive_logical_error_rate.run"></a>

#### run

```python
def run(physical_qubits=PHYSICAL_QUBITS,
        p=ERROR_RATE,
        q=CHECK_ERROR_RATE,
        rounds=ROUNDS,
        max_shots=MAX_SHOTS,
        max_errors=MAX_ERRORS,
        batch=BATCH,
        seed=SEED,
        progress=False,
        figsize=FIGURE_SIZE,
        dpi=RESOLUTION,
        save_to=None)
```

Plot the logical error rate of every code on a fixed number of qubits.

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

<a id="toric_code.experiments.threshold_estimation"></a>

# toric\_code.experiments.threshold\_estimation

<a id="toric_code.experiments.threshold_estimation.failure_rate"></a>

#### failure\_rate

```python
def failure_rate(record)
```

The logical error rate of a point, floored at one failure in its shots.

<a id="toric_code.experiments.threshold_estimation.interpolate_crossing"></a>

#### interpolate\_crossing

```python
def interpolate_crossing(p0, gap0, p1, gap1)
```

Where between two sampled error rates the gap changes sign.

<a id="toric_code.experiments.threshold_estimation.curve_crossing"></a>

#### curve\_crossing

```python
def curve_crossing(small, large)
```

The error rate at which the smaller code starts to overtake the larger.

<a id="toric_code.experiments.threshold_estimation.pairwise_crossings"></a>

#### pairwise\_crossings

```python
def pairwise_crossings(records)
```

Every crossing between two geometries of different distance.

Parameters
----------
records : list of dict
    The collected points, as calculate_logical_error_rates returns them.

Returns
-------
list of dict
    The error rate and two geometry keys of each crossing, lowest p first.

<a id="toric_code.experiments.threshold_estimation.threshold_band"></a>

#### threshold\_band

```python
def threshold_band(records)
```

The lowest and highest pairwise crossing, as an interval in p.

<a id="toric_code.experiments.threshold_estimation.draw_threshold_band"></a>

#### draw\_threshold\_band

```python
def draw_threshold_band(ax, crossings)
```

Shade the threshold region on the physical error rate axis of ax.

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

<a id="toric_code.experiments.threshold_estimation.band_text"></a>

#### band\_text

```python
def band_text(band)
```

Spell out a threshold region, or say that there is none.

<a id="toric_code.experiments.threshold_estimation.band_patch"></a>

#### band\_patch

```python
def band_patch()
```

The legend handle for the shaded region.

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

Plot one curve per geometry, with the threshold region shaded.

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

<a id="toric_code.experiments.max_distance_geometry_share"></a>

# toric\_code.experiments.max\_distance\_geometry\_share

<a id="toric_code.experiments.max_distance_geometry_share.calculate_optimum_percentages"></a>

#### calculate\_optimum\_percentages

```python
def calculate_optimum_percentages(max_physical_qubits)
```

Calculate the share of geometries that reach the largest distance, for every code size.

Parameters
----------
max_physical_qubits : int
    Largest number of physical qubits to look at.

Returns
-------
sizes : list of int
    The even numbers of physical qubits, from 2 upwards.

percentages : list of float
    The percentage of all (alpha, delta, beta) reaching the largest distance.

distances : list of int
    The largest distance on each size.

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

Plot the share of geometries reaching the best distance against the code size.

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
    Width and height of the figure in inches.

dpi : int, optional
    Resolution in dots per inch.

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
    Largest number of physical qubits to look at.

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
    The (alpha, delta) lattice geometries.

betas : list of int
    Twist parameters for which the distances are calculated.

Returns
-------
list of list of int
    One list per geometry, holding its distance at each twist in betas.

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
    The (alpha, delta) lattice geometries.

betas : list of int
    Twist parameters used in the calculation.

distances : list of list of int
    Calculated distances for each geometry and twist parameter.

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
    Lattice geometries (alpha, delta) to compare.

betas : list of int, optional
    Twist parameters to sweep.

figsize : tuple of float, optional
    Width and height of the figure in inches.

dpi : int, optional
    Resolution in dots per inch.

save_to : str or pathlib.Path, optional
    Where to write the figure.

<a id="toric_code.experiments.exhaustive_distance_list"></a>

# toric\_code.experiments.exhaustive\_distance\_list

<a id="toric_code.experiments.exhaustive_distance_list.calculate_distances"></a>

#### calculate\_distances

```python
def calculate_distances(physical_qubits)
```

Calculate the distance of every code built on a fixed number of qubits.

Parameters
----------
physical_qubits : int
    Number of physical qubits n, which must be even.

Returns
-------
lattices : list of tuple
    The (alpha, delta) geometries, one per row of the grid.

grid : numpy.ndarray
    Distances indexed by [row, beta], NaN where beta is not below delta.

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
    Width and height of the figure in inches.

dpi : int, optional
    Resolution in dots per inch.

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
    Number of physical qubits n.

figsize : tuple of float, optional
    Width and height of the figure in inches.

dpi : int, optional
    Resolution in dots per inch.

save_to : str or pathlib.Path, optional
    Where to write the figure.

<a id="toric_code.core"></a>

# toric\_code.core

<a id="toric_code.core.ToricCode"></a>

## ToricCode Objects

```python
class ToricCode()
```

Kitaev toric code on a (possibly twisted) periodic square lattice.

Lattice, alpha columns by delta rows of vertices:
  top <-> bottom: (x, y) ~ (x, y + delta)
  right -> left:  (x, y) ~ (x + alpha, y + beta), so you come back beta rows lower

Qubits, on the edges, with N = alpha * delta:
  h(i, j): (i, j) -> (i+1, j)   qubits 0, ..., N-1
  v(i, j): (i, j) -> (i, j+1)   qubits N, ..., 2N-1

Checks, both numbered by vertex k = i * delta + j:
  star k:      the 4 edges touching the vertex
  plaquette k: the 4 edges of the square with the vertex at its bottom left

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

Code distance: the length of the shortest loop m*(alpha, beta) + k*(0, delta).

<a id="toric_code.core.geometries"></a>

#### geometries

```python
def geometries(n)
```

The (alpha, delta) pairs with n = 2 * alpha * delta physical qubits.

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

The (alpha, delta, beta) triples that reach max_distance(n), degenerate alpha = 1 included.

<a id="toric_code.core.binary_matrix"></a>

#### binary\_matrix

```python
def binary_matrix(supports, n)
```

Convert operator supports into a binary matrix, one row per operator and one column per edge.

### Example
Z_0 Z_4 Z_5 has support {0, 4, 5}.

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
    Pauli string of length n acting only on the selected edges.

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

Prepare a toric-code ground state using stabilizer measurements and feedback.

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

