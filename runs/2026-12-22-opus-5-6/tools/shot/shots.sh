#!/bin/zsh
# 指定の秒を等倍で撮る(3本ずつ同時): shots.sh 秒… → frames/full_a_<秒>.jpg。V=b を付けると納品物(直す前)を撮って full_b_ に置く
S=/private/tmp/claude-501/s/787324840394/scratchpad; cd $S/shot; V=${V:-a}; if [[ $V == b ]]; then export URL_=file:///Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/index.html; else export URL_=file://$S/ver/index.html; fi; i=0; for t in $@; do (d=t1_${V}_$$_$t; node shoot.mjs $d 1914x1076 $t | grep -v 画面 | grep -v エラーなし; mv $d/000.jpg ../frames/full_${V}_$t.jpg; rm -rf $d) & i=$((i+1)); (( i % 3 == 0 )) && wait; done; wait
