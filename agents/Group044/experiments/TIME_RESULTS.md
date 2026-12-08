# Time Management Experiments

All three agents use the original MCTS (select, expand, simulate, backprop and swap rule unchanged); only the decision of *how long to search* is changed.

## Experiment 04: Early Stopping

**Commit:** b971d3f

**Objective:** Test whether stopping the search once the best move can no longer be overtaken reduces move time without changing the agent's moves.

**Configuration:**
- Board size: 11×11
- Search budget: 1000 iterations (stops early if the result is decided)
- Exploration constant: √2
- Early-stop check: every 25 iterations
- Opponent: Original MCTS baseline
- Seeds: 1–5, playing as both Red and Blue

**Results:**

| Metric | Result |
|---|---|
| Games | 10 |
| Wins | 5 |
| Losses | 5 |
| Win rate | 50% |
| Red starting position | 3/5 |
| Blue starting position | 2/5 |
| Average total move time | 29.143s |
| Baseline average total move time | 29.114s |
| Runtime change | +0.10% |
| Timeouts | 0 |
| Crashes | 0 |

**Conclusion:** Early stopping won 5 out of 10 games and its average move time was within 0.1% of the baseline. Each seed ended with the same colour winning both games, which suggests the stopping rule never triggered and the agent played the same moves as the baseline. With 1000 iterations spread over up to 121 root moves, no move gets a big enough lead to be decided early. Early stopping is only likely to help with much larger search budgets. The baseline uses only about 29s of its 300s clock, so the bigger opportunity is spending more of the clock, not saving it.

## Experiment 05: Fixed Time per Move

**Commit:** b971d3f

**Objective:** Test whether searching for a fixed amount of time per move, instead of a fixed number of iterations, changes the agent's strength.

**Configuration:**
- Board size: 11×11
- Time per move: 1.0s (no iteration limit)
- Exploration constant: √2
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
| Average total move time | 32.286s |
| Baseline average total move time | 26.752s |
| Runtime change | +20.68% |
| Timeouts | 0 |
| Crashes | 0 |

**Conclusion:** Searching for 1 second per move won 7 out of 10 games, using 20.7% more time than the baseline (still only about 11% of the 5-minute clock). A small amount of extra thinking time appears to make the agent stronger, although more games are needed to be confident. Because every move gets the same budget, as much time is spent on late, mostly decided moves as on important early ones.

## Experiment 06: Dynamic Time Allocation

**Commit:** b971d3f

**Objective:** Test whether dividing the remaining clock across the estimated number of moves left uses time more effectively than a fixed budget.

**Configuration:**
- Board size: 11×11
- Total budget: 60s per game (plans to use 90% = 54s)
- Time per move: (budget remaining) ÷ (estimated moves left), minimum 0.05s
- Estimated moves left: max(8, 0.35 × empty cells)
- Exploration constant: √2
- Opponent: Original MCTS baseline
- Seeds: 1–5, playing as both Red and Blue

**Results:**

| Metric | Result |
|---|---|
| Games | 10 |
| Wins | 8 |
| Losses | 2 |
| Win rate | 80% |
| Red starting position | 4/5 |
| Blue starting position | 4/5 |
| Average total move time | 38.817s |
| Baseline average total move time | 29.515s |
| Runtime change | +31.52% |
| Longest game (our agent) | 44.9s |
| Timeouts | 0 |
| Crashes | 0 |

**Conclusion:** Dynamic time allocation won 8 out of 10 games, the best of the three strategies, including 4 out of 5 as Blue. It used 31.5% more time than the baseline, still well under the 5-minute limit. Across the three experiments, more thinking time consistently increased the win rate (50% → 70% → 80%). The agent used only about 39s of its planned 54s, because the estimate of moves left was too high and games ended earlier than expected. Lowering this estimate should let it spend more time on important early moves. As with the other experiments, more games are needed to confirm these results.

## Summary

| Agent | Win rate | Time / game | Baseline time / game | Extra time |
|---|---|---|---|---|
| Early stopping | 50% | 29.1s | 29.1s | +0.1% |
| Fixed 1s per move | 70% | 32.3s | 26.8s | +20.7% |
| Dynamic (60s budget) | 80% | 38.8s | 29.5s | +31.5% |

**Next steps:** tune the moves-left estimate (e.g. 0.25 × empty cells), test larger total budgets, and combine dynamic time allocation with the team's heuristic expansion for an equal-time comparison.