#!/bin/zsh
# 納品物の写し(ver/)に差分を順に当てて検査する: mkver.sh "95 96 …"
S=/private/tmp/claude-501/s/787324840394/scratchpad; rm -rf $S/ver; mkdir $S/ver; cp /Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/* $S/ver/
for n in ${=1}; do ED_BASE=$S/ver/ python3 $S/bin/apply$n.py | grep -E "NG|ずれ" ; [[ ${pipestatus[1]} == 0 ]] || { echo "apply$n で停止"; exit 1; }; done
for f in dance body stage face hall take; do node --check $S/ver/$f.js || exit 1; done; node $S/ver/check.mjs
