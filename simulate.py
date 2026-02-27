"""
Monte Carlo simulation of epidemic phase transition on random graphs G(n, p).
Estimates P(epidemic size > αn) as a function of edge probability p.
"""

import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Parameters
# ---------------------------------------------------------------------------
n = 500                 # number of nodes
alpha = 0.2             # epidemic threshold fraction (epidemic if > 20% infected)
trials = 200            # Monte Carlo simulations per p
p_values = np.linspace(0.001, 0.05, 20)

# Critical threshold: log(n)/n ≈ 0.012 for n=500
p_c = np.log(n) / n


def run_trial(p: float, n: int, alpha: float) -> bool:
    """
    One Monte Carlo trial: generate G(n,p), pick random initial node,
    epidemic size = size of connected component containing that node.
    Returns True if epidemic (size > αn).
    """
    G = nx.erdos_renyi_graph(n, p)
    start_node = np.random.randint(0, n)
    # Component containing start_node (infection spread = component growth)
    component = next(c for c in nx.connected_components(G) if start_node in c)
    epidemic_size = len(component)
    return epidemic_size > alpha * n


def estimate_probability(p: float, n: int, alpha: float, trials: int) -> float:
    """Fraction of trials where epidemic size > αn."""
    large_outbreaks = sum(run_trial(p, n, alpha) for _ in range(trials))
    return large_outbreaks / trials


def main():
    print("Monte Carlo simulation: epidemic phase transition on G(n, p)")
    print(f"  n = {n}, alpha = {alpha}, trials = {trials}")
    print(f"  p_c = log(n)/n ~ {p_c:.6f}\n")

    probabilities = []
    for p in p_values:
        prob = estimate_probability(p, n, alpha, trials)
        probabilities.append(prob)
        print(f"  p = {p:.4f}  ->  P(epidemic) ~ {prob:.3f}")

    probabilities = np.array(probabilities)

    # Plot
    plt.figure(figsize=(8, 5))
    plt.plot(p_values, probabilities, "o-", color="steelblue", linewidth=2, markersize=6)
    plt.axvline(p_c, color="crimson", linestyle="--", linewidth=1.5, label=r"$p_c = \log n / n$")
    plt.xlabel(r"Edge probability $p$", fontsize=12)
    plt.ylabel(r"$P(\text{epidemic size} > \alpha n)$", fontsize=12)
    plt.title("Epidemic phase transition on G(n, p)", fontsize=14)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("phase_transition.png", dpi=150)
    plt.close()
    print("\nPlot saved as phase_transition.png")


if __name__ == "__main__":
    main()
