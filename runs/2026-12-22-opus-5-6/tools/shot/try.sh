#!/bin/zsh
# 納品物の写し(ver/)に差分を当て、検査して、指定の秒を等倍で撮る: try.sh "差分番号…" 名前 秒… → frames/full_<名前>_<n>.jpg
S=/private/tmp/claude-501/s/787324840394/scratchpad; W=/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/; rm -rf $S/ver; mkdir $S/ver; cp $W* $S/ver/
for n in ${=1}; do ED_BASE=$S/ver/ python3 $S/bin/apply$n.py || exit 1; done
for f in dance body stage face hall take; do node --check $S/ver/$f.js || exit 1; done; node $S/ver/check.mjs || exit 1
o=$2; shift 2; cd $S/shot; export URL_=file://$S/ver/index.html; i=0; for t in $@; do (d=tr_$$_$i; node shoot.mjs $d 1914x1076 $t | grep -v 画面; mv $d/000.jpg ../frames/full_${o}_$i.jpg; rm -rf $d) & i=$((i+1)); (( i % 3 == 0 )) && wait; done; wait
