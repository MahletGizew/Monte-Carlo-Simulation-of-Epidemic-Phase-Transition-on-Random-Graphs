# Monte Carlo Simulation of Epidemic Phase Transition on Random Graphs

A simple computational demonstration of the **phase transition** in the Erdős–Rényi random graph \( G(n, p) \): we estimate the probability that a single initial infection leads to a “large” outbreak (epidemic) as a function of the edge probability \( p \).

## What This Demonstrates

- **Percolation threshold**: Below a critical \( p \), the graph has only small components; above it, a **giant component** appears.
- **Critical phenomena**: The probability of a large outbreak jumps sharply near the critical point.
- **Epidemic interpretation**: One infected node; infection spreads along edges. Final outbreak size = size of the connected component containing the initial node. So “epidemic” here means that component has more than \( \alpha n \) nodes.

No time dynamics, recovery, or per-edge infection probability—just component size on \( G(n, p) \), which already captures the phase transition.

## Theory (Brief)

- **Model**: \( G(n, p) \) — \( n \) nodes, each edge present independently with probability \( p \).
- **Critical scaling**: \( p_c \sim \frac{\log n}{n} \) (and related constants) marks the regime where a giant component emerges.
- **Quantity we estimate**:
  \[
  P(\text{epidemic size} > \alpha n)
  \]
  where epidemic size = size of the connected component of a uniformly random initial node.

For small \( p \): components are small → probability near 0.  
For \( p \) near or above \( p_c \): giant component exists → probability rises and approaches 1.

## Requirements

- Python 3.8+
- `numpy`, `networkx`, `matplotlib`

Install with:

```bash
pip install -r requirements.txt
```

## Parameters (in `simulate.py`)

| Parameter   | Value | Meaning |
|------------|--------|---------|
| `n`        | 500    | Number of nodes |
| `alpha`    | 0.2    | Epidemic = outbreak size > 20% of nodes |
| `trials`   | 200    | Monte Carlo runs per value of \( p \) |
| `p_values` | 0.001–0.05 (20 points) | Edge probability sweep |

For \( n = 500 \), \( \frac{\log n}{n} \approx 0.012 \), so the transition is expected in that region.

## How to Run

```bash
python simulate.py
```

This will:

1. For each \( p \) in `p_values`, run `trials` independent \( G(n, p) \) graphs.
2. For each graph, pick one random node and set “epidemic size” = size of its connected component.
3. Estimate \( P(\text{epidemic size} > \alpha n) \) as the fraction of trials where that holds.
4. Plot this probability vs \( p \), with a vertical reference line at \( p_c = \frac{\log n}{n} \).
5. Save the figure as `phase_transition.png`.

## Expected Output

- **Below \( p_c \)**: Estimated probability near 0 (only small components).
- **Near \( p_c \)**: Sharp rise (phase transition).
- **Above \( p_c \)**: Probability close to 1 (giant component dominates).

The plot empirically shows the phase transition and how it aligns with \( p_c = \frac{\log n}{n} \).

## File Layout

```
.
├── README.md           # This file
├── requirements.txt    # Python dependencies
├── simulate.py         # Simulation and plotting
└── phase_transition.png  # Generated plot (after running)
```

## License

Use and modify as you like; no warranty.
