# Exploring Toric Code

By [Nerea Fernandez](https://github.com/nereafernandeez) and [Vasilii Nikonov](https://github.com/vnikonov63).

## Setup

Requires Python 3.9 or newer. From the repository root:

```
python3 -m venv .venv
source .venv/bin/activate     # on Windows: .venv\Scripts\activate
pip install -e ".[test]"
```

Run the tests with `pytest`.

## Companion Notebook & Documentation

A tour of the library: [`notebooks/getting_started.ipynb`](notebooks/getting_started.ipynb).
Full API: [`DOCUMENTATION.md`](DOCUMENTATION.md), generated from the docstrings.
To regenerate it, from the repository root:

```
pip install -e ".[docs]"
pydoc-markdown
```

## Project Structure
![Project Structure Diagram](./images/project_structure.png)
