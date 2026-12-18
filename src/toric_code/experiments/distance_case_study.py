import numpy as np
import matplotlib.pyplot as plt

from toric_code.core import shortest_loop

def calculate_distances(physical_qubits):
    vertices = physical_qubits // 2
    geometries = [(a, vertices // a) for a in range(1, vertices + 1) if vertices % a == 0]
    widest = max(delta for _, delta in geometries)

    grid = np.full((len(geometries), widest), np.nan)
    for row, (alpha, delta) in enumerate(geometries):
        for beta in range(delta):
            grid[row, beta] = shortest_loop(alpha, delta, beta)

    return geometries, grid

def plot_distances(geometries, grid):
    fig, ax = plt.subplots(figsize=(10, 4), layout="constrained")
    mesh = ax.pcolormesh(grid, cmap="viridis")

    ax.set_yticks(np.arange(len(geometries)) + 0.5, [f"{a}x{d}" for a, d in geometries])
    ax.set_xlabel(r"twist $\beta$")
    fig.colorbar(mesh, label="distance $d$")

    plt.show()

def run(physical_qubits):
    geometries, grid = calculate_distances(physical_qubits)
    plot_distances(geometries, grid)