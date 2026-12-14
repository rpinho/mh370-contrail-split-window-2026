#!/bin/zsh
# R2 jobs: 3 at a time, nice, each retried up to 3 times.
cd "$(dirname "$0")/../.."
PY=${PY:-python3}
cat out_v2_r2/jobs_r2.txt | xargs -P 3 -L 1 zsh -c 'for k in 1 2 3; do nice -n 10 '$PY' -I code/v2/r2_plant.py "$@" 2>&1 | grep -v Warning; [ ${pipestatus[1]} -eq 0 ] && break; done' _ > out_v2_r2/run_r2.log 2>&1
echo R2 DONE >> out_v2_r2/run_r2.log
