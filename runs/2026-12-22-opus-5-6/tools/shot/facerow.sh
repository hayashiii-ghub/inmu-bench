#!/bin/zsh
# 1人の顔を、時刻ごとに 上=描画 下=動画 で並べる（8つで1段・3段まで）: facerow.sh out.jpg 人1-5 秒…
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; o=$1; who=$2; shift 2; T=($@); k=fr$$; n=$#; j=()
for ((s=1; s<=n; s+=8)); do ./full.sh ${k}_$(( (s-1)/8 )) ${T[$s,$((s+7))]} & done | grep -v 画面 | sort | uniq -c; wait
node heads.mjs $T > $k.json; /usr/bin/python3 - $o $who $k $T <<'P'
import sys,json; from PIL import Image
o,w,k,*T=sys.argv[1:]; H=json.load(open(k+'.json')); R=(len(T)+7)//8; W=240; s=Image.new('RGB',(8*W,R*2*W))
for i,t in enumerate(T):
    x,y,m=H[t][int(w)-1]; h=max(13*m,24); b=[int(x-h),int(y-h*.85),int(x+h),int(y+h*1.15)]
    for r,p in enumerate([f'../frames/full_{k}_{i//8}_{i%8}.jpg',f'../f30h/{round(float(t)*30)+1:04d}.jpg']): s.paste(Image.open(p).convert('RGB').crop(b).resize((W,W),Image.LANCZOS),((i%8)*W,(i//8*2+r)*W))
s.save(o,quality=92)
P
rm -f $k.json ../frames/full_${k}*
