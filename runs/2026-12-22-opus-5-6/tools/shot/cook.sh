#!/bin/zsh
# 料理人の版を当てて比べる: cook.sh 番号 out.jpg "秒:x0,y0,x1,y1" …
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; P=/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance
/usr/bin/python3 ../bin/apply$1.py && /usr/bin/python3 ../bin/cookkeys.py >/dev/null && for f in dance body stage face hall; do node --check $P/$f.js || exit 1; done && node $P/check.mjs && ./zoom.sh $2 ${@:3}
