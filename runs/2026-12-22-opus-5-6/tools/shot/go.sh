#!/bin/zsh
# 差分を当てて、構文と姿勢を確かめる: go.sh 番号
cd /Users/hayashi/work/sandbox/2026-12-22/rooftop-dance && python3 /private/tmp/claude-501/s/787324840394/scratchpad/bin/apply$1.py || exit 1
for f in dance body stage face hall; do node --check $f.js || exit 1; done; node check.mjs
