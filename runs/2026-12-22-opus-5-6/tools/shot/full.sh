#!/bin/zsh
# 食堂の全体を何コマか撮って残す: full.sh 名前 秒... → frames/full_<名前>_<n>.png
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; o=$1; shift; d=fu_$$; node shoot.mjs $d 1914x1076 "$@" || { rm -rf $d; exit 1; }
i=0; for t in "$@"; do mv $d/$(printf %03d $i).jpg ../frames/full_${o}_$i.jpg; i=$((i+1)); done; rm -rf $d
