## Experiment 01 — Progressive Widening

**Commit:** ed96d12

**Objective:** Investigate whether progressive widening improves playing strength by allowing deeper exploration before fully expanding each node.

**Configuration:**
- Board size: 11×11
- Search budget: 1000 iterations
- Exploration constant: √2
- k = 2.0
- α = 0.5
- Opponent: Original MCTS baseline
- Seeds: 1–5, both starting positions

**Results:**

| Metric | Result |
|---|---|
| Games | 10 |
| Wins | 7 |
| Losses | 3 |
| Win rate | 70% |
| Red starting position | 4/5 |
| Blue starting position | 3/5 |
| Average move time (total per game) | 55.616s |
| Baseline average move time (total per game) | 55.120s |
| Runtime increase | 0.90% |
| Timeouts | 0 |
| Crashes | 0 |

**Conclusion:** Preliminary results suggest that progressive widening may improve playing strength with minimal computational overhead. Further benchmarking and parameter tuning are required to validate these findings.