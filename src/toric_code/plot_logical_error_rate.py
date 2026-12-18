
import numpy as np
import matplotlib.pyplot as plt
import sinter

from toric_code.logical_error_rate import logical_error_rate
from toric_code import ToricCode
from toric_code.core import shortest_loop
from toric_code.stim_interface import memory_circuit



prob_th = np.linspace(0, 0.3, 15)
shots_th = 100_000
alpha_th = [4, 6, 8, 10]

d_th = []
p_L = np.zeros((len(alpha_th), len(prob_th)))
p_L_lower = np.zeros_like(p_L)
p_L_upper = np.zeros_like(p_L)


# Simulate logical error rates
for i, b in enumerate(alpha_th):

    lattice_th = ToricCode(b)
    d_th.append(shortest_loop(b, b, 0))

    for j, p in enumerate(prob_th):

        circ_th = memory_circuit(lattice_th, p)

        logical, errors, shots = logical_error_rate(
            circ_th,
            max_shots=shots_th
        )

        # Calculate Sinter likelihood interval
        fit = sinter.fit_binomial(
            num_shots=shots,
            num_hits=errors,
            max_likelihood_factor=1000
        )

        # Estimated logical error probability.
        p_L[i, j] = fit.best 
        # Lower limit of the plausible values for the true logical error probability.
        p_L_lower[i, j] = fit.low
        # Upper limit of the plausible values for the true logical error probability.
        p_L_upper[i, j] = fit.high


# Plot logical error rates with uncertainty
fig, ax = plt.subplots(figsize=(6.5, 3.8), layout="constrained")

for i, d in enumerate(d_th):

    # Length of lower error bars
    lower = p_L[i, :] - p_L_lower[i, :]
    # Length of upper error bars
    upper = p_L_upper[i, :] - p_L[i, :]

    ax.errorbar(
        prob_th,
        p_L[i, :],
        yerr=[lower, upper],
        fmt='o-',
        capsize=3,
        label=f"d = {d}",
        ms=2.5,
        lw=1
    )

ax.set(
    xlabel="Data depolarization probability p",
    ylabel="Logical Z error probability"
)

ax.set_xscale("log")
ax.set_yscale("log")
ax.legend()
ax.grid(alpha=0.2)

plt.show()
