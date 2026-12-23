#!/bin/sh
# refit every slide in N short runs, one browser at a time, then merge and rebuild. ./fitall.sh [N]
cd "$(dirname "$0")"; N=${1:-4}; D=../../lectures/lecture-5/presentation.html
python3 build.py > /dev/null || exit 1
i=0; while [ $i -lt $N ]; do PART=$i/$N nice -n 10 node check.mjs $D fit & if [ $((i%2)) -eq 1 ]; then wait; fi; i=$((i+1)); done; wait  # two browsers at a time, never more
python3 - <<P
import json,glob,os
o={}
fs=sorted(glob.glob('fit*.part')); assert len(fs)==int('$N'), fs
for f in fs: o.update(json.load(open(f))); os.remove(f)
json.dump(o,open('fit.json','w'))
print('fitted',len(o))
P
HASH=save python3 build.py | tail -5
