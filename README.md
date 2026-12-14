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
pytest tests/test_lattice.py
pytest tests/test_lattice.py::test_standard_lattice_edges
```

The source code is in `src/toric_code/` and the tests are in `tests/`. For a quick tour of the library, open `notebooks/getting_started.ipynb` (you may need `pip install jupyter` first). Old notebooks and notes are in `Archive/`.
