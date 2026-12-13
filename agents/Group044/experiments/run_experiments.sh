#!/bin/bash

CLS=Budget1000Agent; TAG=b1000
EXP="agents.Group044.experiments.SearchBudgetAgent $CLS"
BASE="agents.Group044.MonteCarloAgent MonteCarloAgent"
L=agents/Group044/experiments/logs/search_budget

for S in $(seq 1 5); do
  python3 Hex.py -p1 "$EXP" -p2 "$BASE" -p1Name Experimental -p2Name Baseline --seed $S -l $L/${TAG}_s${S}_red.log
  python3 Hex.py -p1 "$BASE" -p2 "$EXP" -p1Name Baseline -p2Name Experimental --seed $S -l $L/${TAG}_s${S}_blue.log
done