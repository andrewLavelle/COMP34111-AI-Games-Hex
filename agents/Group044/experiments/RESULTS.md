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

## Experiment 02 — Shortest-Path-Guided Expansion

**Objective:** Investigate whether heuristic-guided expansion improves playing strength by prioritising promising moves instead of selecting untried moves uniformly at random.

**Configuration:**
- Board size: 11×11
- Search budget: 1000 iterations
- Exploration constant: √2
- Candidate sample size: 5
- Evaluation: Opponent shortest-path distance − own shortest-path distance
- Shortest-path algorithm: 0–1 BFS
- Progressive widening: Disabled
- Opponent: Original MCTS baseline
- Seeds: 1–5, both starting positions

**Results:**

| Metric | Result |
|---|---|
| Games | 10 |
| Wins | 8 |
| Losses | 2 |
| Win rate | 80% |
| Red starting position | 5/5 |
| Blue starting position | 3/5 |
| Average total move time | 164.747s |
| Baseline average total move time | 43.552s |
| Runtime increase | 278.27% |
| Timeouts | 0 |
| Crashes | 0 |

**Conclusion:** Preliminary results suggest that shortest-path-guided expansion can improve playing strength at a fixed iteration budget. However, evaluating multiple candidate moves introduces substantial computational overhead. Further experiments will investigate eliminating unnecessary board copies, reducing candidate sample size and limiting heuristic evaluation to shallower nodes. Equal-time-budget comparisons are required to determine whether the improvement remains beneficial under practical time constraints.