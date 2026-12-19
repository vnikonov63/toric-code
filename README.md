# Exploring Toric Code

By [Nerea Fernandez](https://github.com/nereafernandeez) and [Vasilii Nikonov](https://github.com/vnikonov63).

## Setup

You need Python 3.9 or newer. From the repository root, create a virtual environment and install the package together with its dependencies:

```
python3 -m venv .venv
source .venv/bin/activate     # on Windows: .venv\Scripts\activate
pip install -e ".[test]"
```

The `-e` flag installs the package in editable mode, so changes in `src/toric_code/` take effect without reinstalling. After this you can `import toric_code` from anywhere, including notebooks, as long as the virtual environment is active.

To run the tests:

```
pytest
```

To run one test file or a single test:

```
pytest tests/test_circuits.py
pytest tests/test_circuits.py::test_memory_circuit_qubits
```

The source code is in `src/toric_code/`, the experiments in `src/toric_code/experiments/`, and the tests are in `tests/`. For a quick tour of the library, open `notebooks/getting_started.ipynb` (you may need `pip install jupyter` first). Old notebooks and notes are in `Archive/`.

## The `ToricCode` class

Everything in the package revolves around one object. `ToricCode` owns the geometry — the vertices, the qubits on the edges, the star and plaquette stabilizers, the logical loops, and the binary check matrices built from them — and every other module takes a `ToricCode` and does something with it.

```python
from toric_code import ToricCode, memory_circuit

code = ToricCode(3)                 # the [[18, 2, 3]] square torus
code = ToricCode(4, 8, 4)           # 4 columns, 8 rows, twist 4
print(code)                         # ToricCode(alpha=4, delta=8, beta=4)  [[64, 2, 8]]

code.draw()                         # the lattice with each qubit on its edge
circuit = memory_circuit(code, p=0.05, rounds=2)
```

`ToricCode(alpha, delta, beta)` builds a torus of `alpha` columns by `delta` rows, where walking off the right edge brings you back on the left `beta` rows lower. `beta = 0` is the ordinary torus and `ToricCode(L)` is the usual square one.

| | |
|---|---|
| `n`, `k`, `d` | code parameters; `code_parameters()` formats them as `[[n, k, d]]` |
| `vertices`, `ends` | lattice coordinates and the two endpoints of each qubit |
| `star_checks`, `plaquette_checks` | X-type and Z-type stabilizer supports |
| `Xloops`, `Zloops` | the two logical X and two logical Z loops |
| `HX`, `HZ`, `LX`, `LZ` | the same data as binary matrices over GF(2) |
| `h(x, y)`, `v(x, y)`, `vertex(x, y)`, `edge(q)` | moving between coordinates and qubit indices |
| `stars_of(q)`, `plaquettes_of(q)` | the checks containing a given qubit |
| `draw()`, `draw_tiled()` | print the lattice, optionally tiled to show the twist |

The class lives in `toric_code/core.py`. Experiments are kept out of the top-level namespace and must be imported by hand, because they pull in matplotlib.

## Experiments

Experiments live in `src/toric_code/experiments/`, one self-contained module each. An experiment owns its parameters, computes its data, and draws its figure; nothing runs on import, so it is started by calling its `run()`, which also returns the numbers behind the figure.

```python
from toric_code.experiments import distance_vs_twist

distances = distance_vs_twist.run()                                  # default parameters
distances = distance_vs_twist.run(geometries=[(3, 9)], betas=range(6))
```

| | |
|---|---|
| `distance_vs_twist` | code distance as a function of the twist parameter |
| `n_physical_qubits_distance_case_study` | code distance across every geometry and twist on a fixed number of qubits |
| `error_strings` | open and closed Pauli strings, and logical errors |

They are showcased in the Experiments section of `notebooks/getting_started.ipynb`. To add one, drop a new module in that directory exposing a `run()`, and give it a cell in the notebook.
