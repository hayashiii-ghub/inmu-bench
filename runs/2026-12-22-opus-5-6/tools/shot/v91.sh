#!/bin/zsh
# 差分91だけを写しに当てて、面を動画の線と比べる
S=/private/tmp/claude-501/s/787324840394/scratchpad; cp /Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/* $S/ver/; ED_BASE=$S/ver/ python3 $S/bin/apply91.py && node --check $S/ver/body.js && cd $S/shot && export APP=$S/ver/ && node bust4.mjs
