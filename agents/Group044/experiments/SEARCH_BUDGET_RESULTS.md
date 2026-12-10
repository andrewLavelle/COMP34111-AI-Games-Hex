# Search Budget Experiments

All agents used in experimention follow the initial baseline configuration with the exception of the independent variable that is the search budget.

## Experiment 07: Search Budget

**Commit:** 

**Objective:** To determine whether the number of iterations improves performance enough to account for the increase in computation time.

**Configuration:**
- Board size: 11x11
- Exploration constant: √2
- Opponent: MCTS baseline agent
- Seeds: 1-5 as both red and blue

### Results

**Playing Strength**
| Iterations | Games | Wins | Losses | Win rate | Red wins | Blue wins |
|---:|---:|---:|---:|---:|---:|---:|
| 250 | 10 | 0 | 10 | 0% | 0/5 | 0/5 |
| 500 | 10 | 1 | 9 | 10% | 0/5 | 1/5 |
| 1000 | 10 | 5 | 5 | 50% | 3/5 | 2/5 |
| **2000** | **10** | **10** | **0** | **100%** | **5/5** | **5/5** |
| 4000 | 10 | 9 | 1 | 90% | 4/5 | 5/5 |

**Computational Performance**
| Iterations | Experimental time/game | Baseline time/game | Time/move | Timeouts | Crashes |
|---:|---:|---:|---:|---:|---:|
| 250 | 20.925s | 88.002s | 0.549s | 0 | 0 |
| 500 | 39.923s | 82.197s | 1.171s | 0 | 0 |
| 1000 | 65.586s | 64.984s | 1.890s | 0 | 0 |
| 2000 | 146.843s | 71.160s | 4.752s | 0 | 0 |
| 4000 | 237.314s | 57.193s | 9.049s | 1 | 0 |

**Relative performance**
| Iterations | Win rate change | Change in time/move |
|---:|---:|---:|
| 250 | -50 pp | -71.0% |
| 500 | -40 pp | -38.0% |
| 1000 | 0 pp | 0% |
| 2000 | +50 pp | +151.4% |
| 4000 | +40 pp | +378.8% |

**Conclusion:** A 2000 iteration budget appears to hit the optimal trade off between the playing strength and time per move. The 2000 iterations agent never lost a game whereas the 4000 iteration agent suffered from a timeout, indicating it spent too long running iterations. The 250 and 500 iteration agents were simply not strong enough to compete with the 1000 iteration baseline though this was expected.