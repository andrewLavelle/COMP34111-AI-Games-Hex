# Exploration Constant Experiments

All agents used in experimention follow the initial baseline configuration with the exception of the independent variable that is the exploration constant.

## Experiment 08: Exploration Constant

**Commit:** 

**Objective:** To determine whether prioritising exploration or exploitation is more beneficial to the agent's playing strength.

**Configuration:**
- Board size: 11x11
- Search budget: 1000 iterations
- Opponent: MCTS baseline agent
- Seeds: 1-5 as both red and blue

### Results

**Playing Strength**

| Exploration constant | Games | Wins | Losses | Win rate | Red wins | Blue wins |
|---:|---:|---:|---:|---:|---:|---:|
| **0** | **10** | **10** | **0** | **100%** | **5/5** | **5/5** |
| **0.25** | **10** | **10** | **0** | **100%** | **5/5** | **5/5** |
| 0.5 | 10 | 8 | 2 | 80% | 4/5 | 4/5 |
| 1 | 10 | 6 | 4 | 60% | 3/5 | 3/5 |
| 2 | 10 | 4 | 6 | 40% | 2/5 | 2/5 |
| 4 | 10 | 2 | 8 | 20% | 1/5 | 1/5 |

**Computational Efficiency**

| Exploration constant | Experimental time/game | Baseline time/game | Time/move | Timeouts | Crashes |
|---:|---:|---:|---:|---:|---:|
| 0 | 43.637s | 43.703s | 2.160s | 0 | 0 |
| 0.25 | 56.939s | 55.748s | 2.125s | 0 | 0 |
| 0.5 | 45.990s | 45.955s | 1.428s | 0 | 0 |
| 1 | 46.825s | 46.522s | 1.571s | 0 | 0 |
| 2 | 65.030s | 65.751s | 2.078s | 0 | 0 |
| 4 | 77.143s | 77.819s | 2.155s | 0 | 0 |

**Conclusion:** Both C=0 and C=0.25 achieved a 100% win rate and the win rate decreased beyond this. However C=0.5 had the fastest average move time with whilst maintaining an 80% win rate. There were no timeouts for any experiment as the exploration constant does not hugely affect the time taken.