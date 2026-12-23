#!/bin/zsh
# 作品の写し(ver/)に差分を当て、頭・表情・胸の表を合わせ、検査する: ver.sh 差分番号…
S=/private/tmp/claude-501/s/787324840394/scratchpad; W=/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/; rm -rf $S/ver; mkdir $S/ver; cp $W* $S/ver/
for n in $@; do ED_BASE=$S/ver/ python3 $S/bin/apply$n.py || exit 1; done
node $S/shot/sideset.mjs $W $S/ver/ > $S/shot/sideset.txt || exit 1; grep 残り $S/shot/sideset.txt
for f in dance body stage face hall take; do node --check $S/ver/$f.js || exit 1; done
node $S/ver/check.mjs
