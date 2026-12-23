#!/bin/sh
# build, fit the slides that changed, build again with the fitted sizes, report. ALL=1 refits everything.
cd "$(dirname "$0")"; D=../../lectures/lecture-5/presentation.html; T=${TMPDIR:-/tmp}/l5b.txt
python3 build.py > $T || { cat $T; exit 1; }
C=$(grep '^CHANGED=' $T | cut -d= -f2); [ -n "$ALL" ] && C=""
if [ -n "$C$ALL" ]; then
  CHANGED="$C" nice -n 12 node check.mjs $D fit
fi
HASH=save python3 build.py
