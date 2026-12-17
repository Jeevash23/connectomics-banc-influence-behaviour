#!/usr/bin/env bash
# P5 pilot: setup, fetch, then the pilot script. Runs on the EC2 machine only.
set -euo pipefail
mkdir -p ~/work/p5/pilot/out
bash ~/work/p5/pilot/box/setup.sh > ~/work/p5/pilot/out/setup.log 2>&1 &
bash ~/work/p5/pilot/box/fetch.sh > ~/work/p5/pilot/out/fetch.log 2>&1
wait
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH=$(cat ~/cic/path.txt)
~/env/bin/python ~/work/p5/pilot/box/toy_test.py > ~/work/p5/pilot/out/toy_test.log 2>&1 || true
/usr/bin/time -v ~/env/bin/python ~/work/p5/pilot/box/pilot.py > ~/work/p5/pilot/out/run.log 2> ~/work/p5/pilot/out/time.log
echo RUN-DONE
