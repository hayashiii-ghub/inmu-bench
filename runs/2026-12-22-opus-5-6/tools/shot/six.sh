#!/bin/zsh
# 6つの時刻を 左=描画 右=動画 で並べる（3本同時に撮る）: six.sh out.jpg 秒×6
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; o=$1; shift; k=sx$$
(./full.sh ${k}a $1 $2 & ./full.sh ${k}b $3 $4 & ./full.sh ${k}c $5 $6 & wait) 2>&1 | grep -v 画面 | sort | uniq -c
/usr/bin/python3 - $o $k $@ <<'P'
import sys,glob,os; from PIL import Image
o,k,*T=sys.argv[1:]; s=Image.new('RGB',(1920,1620))
for i,t in enumerate(T):
    n=f"../frames/full_{k}{'abc'[i//2]}_{i%2}.jpg"
    for j,im in enumerate([Image.open(n),Image.open(f'../f30h/{round(float(t)*30)+1:04d}.jpg')]): s.paste(im.convert('RGB').resize((960,540) if len(T)<=3 else (480,270),Image.LANCZOS),((i%2)*960+j*480,(i//2)*270))
s.crop((0,0,1920,270*((len(T)+1)//2))).save(o,quality=93)
P
rm -f ../frames/full_${k}*
