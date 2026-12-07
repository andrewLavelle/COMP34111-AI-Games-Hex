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

## Experiment 03 — Optimised Heuristic Expansion

**Objective:** Reduce the computational overhead of shortest-path-guided expansion without changing its evaluation or move selection behaviour.

**Modification:** Replace candidate board deepcopies with temporary stone placement and restoration using a try/finally block.

**Configuration:**
- Same configuration as Experiment 02
- Candidate sample size: 5
- Maximum board deepcopies per expansion reduced from 6 to 1

**Correctness and microbenchmark results:**

| Metric | Result |
|---|---|
| Evaluation equivalence tests | 546/546 passed |
| Board state preservation | All tests passed |
| Number of benchmark evaluations | 5000 |
| Original evaluation time | 4.6629s |
| Optimised evaluation time | 1.3921s |
| Evaluation speedup | 3.35x |
| Evaluation time reduction | 70.15% |

**Game benchmark results:**

| Metric | Result |
|---|---|
| Games | 10 |
| Wins | 8 |
| Losses | 2 |
| Win rate | 80% |
| Red starting position | 5/5 |
| Blue starting position | 3/5 |
| Average total move time | 84.936s |
| Move sequence equivalence (E02 vs E03) | 10/10 identical |
| Baseline average total move time | 45.967s |
| Original heuristic average time | 164.747s |
| Agent speedup over E02 | 1.94x |
| Agent runtime reduction | 48.44% |
| Timeouts | 0 |
| Crashes | 0 |

**Conclusion:** Eliminating unnecessary board copies substantially reduced computational overhead while preserving evaluation scores and observed game outcomes. The optimised implementation achieved the same 80% win rate as the original heuristic while reducing average agent execution time by 48.44%. Further experiments will investigate candidate sample size and heuristic application depth.