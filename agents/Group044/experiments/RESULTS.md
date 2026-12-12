## Experiment 01: Progressive Widening

**Commit:** ed96d12

**Objective:** Test whether progressive widening improves the agent by allowing it to explore deeper into the search tree before expanding all available moves.

**Configuration:**
- Board size: 11×11
- Search budget: 1000 iterations
- Exploration constant: √2
- k = 2.0
- α = 0.5
- Opponent: Original MCTS baseline
- Seeds: 1–5, playing as both Red and Blue

**Results:**

| Metric | Result |
|---|---|
| Games | 10 |
| Wins | 7 |
| Losses | 3 |
| Win rate | 70% |
| Red starting position | 4/5 |
| Blue starting position | 3/5 |
| Average total move time | 55.616s |
| Baseline average total move time | 55.120s |
| Runtime increase | 0.90% |
| Timeouts | 0 |
| Crashes | 0 |

**Conclusion:** Progressive widening won 7 out of 10 games against the original MCTS agent. The runtime was almost the same as the baseline, with only a 0.90% increase. These results are promising, although more games and different values of k and α would need to be tested before drawing a stronger conclusion.

## Experiment 02: Shortest-Path-Guided Expansion

**Objective:** Test whether using a shortest-path heuristic to select moves during expansion performs better than randomly selecting an untried move.

**Configuration:**
- Board size: 11×11
- Search budget: 1000 iterations
- Exploration constant: √2
- Candidate sample size: 5
- Evaluation: Opponent shortest-path distance − own shortest-path distance
- Shortest-path algorithm: 0–1 BFS
- Progressive widening: Disabled
- Opponent: Original MCTS baseline
- Seeds: 1–5, playing as both Red and Blue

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

**Conclusion:** The heuristic-guided agent won 8 out of 10 games, including all 5 games as Red. However, evaluating multiple candidate moves during expansion made the agent considerably slower than the baseline.

The next step is to reduce this overhead by avoiding unnecessary board copies. Other possible improvements include reducing the number of candidates and only using the heuristic at shallower depths of the search tree. Since both agents were tested with the same number of iterations rather than the same amount of time, an equal-time comparison would also be useful.

## Experiment 03: Optimised Heuristic Expansion

**Objective:** Improve the runtime of heuristic-guided expansion without changing how moves are evaluated or selected.

**Modification:** Instead of creating a deepcopy of the board for each candidate move, temporarily place the stone on the board, evaluate the position and restore the original board state using a try/finally block.

**Configuration:**
- Same configuration as Experiment 02
- Candidate sample size: 5
- Maximum number of board deepcopies per expansion reduced from 6 to 1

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

**Conclusion:** Removing unnecessary board copies made the heuristic evaluation 3.35 times faster. All 546 equivalence tests passed, and the board state was correctly restored after each evaluation.

The optimised agent achieved the same 80% win rate as the original heuristic agent and produced identical move sequences in all 10 games. Its average total move time decreased from 164.747s to 84.936s, a reduction of 48.44%.

The agent is still slower than the original MCTS baseline, but the optimisation has reduced the cost of using the heuristic without affecting its behaviour in the tested games. Further improvements could involve testing smaller candidate sample sizes or limiting heuristic evaluation to shallower nodes.

## Experiment 09: Combined Progressive Widening and Heuristic Expansion

**Commit:** c699201

**Objective:** Test whether combining progressive widening and optimised heuristic expansion improves playing strength compared to using either approach individually.

**Configuration:**

- Board size: 11×11
- Search budget: 1000 iterations
- Exploration constant: √2
- k = 2.0
- α = 0.5
- Candidate sample size: 5
- Heuristic: Optimised shortest-path evaluation
- Seeds: 1–5, playing as both Red and Blue

**Playing strength:**

| Opponent               | Games | Wins | Losses | Win rate | Red wins | Blue wins |
| ---------------------- | ----: | ---: | -----: | -------: | -------: | --------: |
| Original MCTS baseline |    10 |    9 |      1 |      90% |      4/5 |       5/5 |
| Progressive widening   |    10 |    8 |      2 |      80% |      3/5 |       5/5 |
| Optimised heuristic    |    10 |    6 |      4 |      60% |      4/5 |       2/5 |
| Total                  |    30 |   23 |      7 |   76.67% |    11/15 |     12/15 |

**Computational performance:**

| Opponent               | Combined time/game | Opponent time/game | Runtime change | Timeouts | Crashes |
| ---------------------- | -----------------: | -----------------: | -------------: | -------: | ------: |
| Original MCTS baseline |            93.612s |            50.779s |        +84.35% |        0 |       0 |
| Progressive widening   |            78.641s |            42.519s |        +84.95% |        0 |       0 |
| Optimised heuristic    |            71.013s |            71.055s |         −0.06% |        0 |       0 |

**Conclusion:** The combined agent performed well against all three opponents, winning 23 out of 30 games. It achieved a 90% win rate against the original baseline and an 80% win rate against progressive widening alone.

Against the optimised heuristic agent, it achieved a 60% win rate with almost identical average runtime. This suggests that progressive widening and heuristic-guided expansion may work well together.

However, the sample size is small and the agents were tested using equal iteration budgets rather than equal time budgets. Further testing under equal time budgets and parameter tuning would help determine the best configuration.
