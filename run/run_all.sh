#!/usr/bin/env bash
# P5 primary run on one EC2 machine: setup, data, predictors, analysis.
# Usage: run_all.sh            (primary; needs outcomes/dn_outcomes.csv, sealed)
#        run_all.sh --test     (code check: pseudo-types from non-descending neurons, synthetic outcomes, 2 draws)
set -euo pipefail
cd ~/work/p5
mkdir -p results
bash run/setup.sh > results/setup.log 2>&1 &
bash run/fetch.sh > results/fetch.log 2>&1
wait
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH=$(cat ~/cic/path.txt)
PY=~/env/bin/python
if [ "${1:-}" = "--test" ]; then
  /usr/bin/time -v $PY code/run_primary.py --test --draws 2 --first 9100 --out results/predictors > results/predictors.log 2> results/time_predictors.log
  $PY run/synthetic_outcomes.py results/predictors/neurons.csv results/synthetic_outcomes.csv
  /usr/bin/time -v $PY code/analyse.py --outcomes results/synthetic_outcomes.csv --pred results/predictors --out results > results/analyse.log 2> results/time_analyse.log
else
  (cd outcomes && sha256sum -c SEALED.sha256) | tee results/outcomes-check.txt
  /usr/bin/time -v $PY code/run_primary.py --draws 100 --out results/predictors > results/predictors.log 2> results/time_predictors.log
  /usr/bin/time -v $PY code/analyse.py --outcomes outcomes/dn_outcomes.csv --pred results/predictors --out results > results/analyse.log 2> results/time_analyse.log
fi
echo RUN-DONE
