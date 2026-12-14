#!/bin/zsh
cd "$(dirname "$0")/../.."
# modis: 2 in parallel; viirs: serial (about 0.9 GB each). Each job retried up to 3 times.
run() { for k in 1 2 3; do nice -n 10 ${PY:-python3} -I code/v2/split.py zmap "$@" 2>&1 | grep -v Warning && break; done }
export -f run 2>/dev/null
( cat out_v2/jobs_modis.txt | while read a; do echo $a; done | xargs -P 2 -L 1 zsh -c 'for k in 1 2 3; do nice -n 10 ${PY:-python3} -I code/v2/split.py zmap "$@" 2>&1 | grep -v Warning; [ $? -eq 0 ] && break; done' _ ) > out_v2/stage1_modis.log &
( cat out_v2/jobs_viirs.txt | xargs -P 1 -L 1 zsh -c 'for k in 1 2 3; do nice -n 10 ${PY:-python3} -I code/v2/split.py zmap "$@" 2>&1 | grep -v Warning; [ $? -eq 0 ] && break; done' _ ) > out_v2/stage1_viirs.log &
wait
echo STAGE1 DONE
