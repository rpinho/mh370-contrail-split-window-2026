#!/bin/zsh
# R1 jobs: 3 at a time, nice, each retried up to 3 times (the Mini SIGTERMs under memory pressure).
cd "$(dirname "$0")/../.."
cat out_v2_r1/jobs_r1.txt | xargs -P 3 -L 1 zsh -c 'for k in 1 2 3; do nice -n 10 ${PY:-python3} -I code/v2/r1_plant.py "$@" 2>&1 | grep -v Warning; [ ${pipestatus[1]} -eq 0 ] && break; done' _ > out_v2_r1/run_r1.log 2>&1
echo R1 DONE >> out_v2_r1/run_r1.log
