#!/bin/zsh
# 横顔のカットを組み直して撮り、耳の明るさの補正と首の色を測る: look.sh [fit]
S=/private/tmp/claude-501/s/787324840394/scratchpad; cd $S/shot; set -o pipefail
./ver.sh 91 92 93 94 | tail -2 || exit 1; O=$(KEEP=pv4 ./vcut.sh frames/ph.jpg 632 3 507 520 527 534 541 548); echo $O | cut -c1-400; [[ $O == *rror* ]] && exit 1
cd $S; F=(520:frames/pv4/001.jpg 527:frames/pv4/002.jpg 534:frames/pv4/003.jpg 541:frames/pv4/004.jpg 548:frames/pv4/005.jpg)
if [[ $1 == fit ]]; then (cd shot; URL_=file://$S/ver/index.html node earmap.mjs ear.json 1914x1076 520 527 534 541 548 | tail -1); uv run -q --with numpy --with pillow python -I bin/earfit.py $F; fi
for a in "534:frames/pv4/003.jpg 首:560,720 首:560,800 首:600,860 首:640,760 首:640,840 首:700,880" "520:frames/pv4/001.jpg 首:620,760 首:620,860 首:700,760 首:700,860 首:760,900" "541:frames/pv4/004.jpg 首:620,290 首:620,360 首:690,330 首:760,400 首:820,440"; do uv run -q --with numpy --with pillow python -I bin/ratio.py ${=a}; done
uv run -q --with pillow python -I bin/duo.py frames/z.jpg 534:frames/pv4/003.jpg:380,380,980,1076 520:frames/pv4/001.jpg:380,380,980,1076 780
