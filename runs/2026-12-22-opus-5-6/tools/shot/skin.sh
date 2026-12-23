#!/bin/zsh
# 屋上の各時刻で、5人の顔のまんなか（目の下〜口の上）の色の中央値を描画と動画で比べる: skin.sh 秒…
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; T=($@); k=sk$$; n=$#; a=(${T[1,$((n/3))]}); b=(${T[$((n/3+1)),$((2*n/3))]}); c=(${T[$((2*n/3+1)),$n]})
(./full.sh ${k}a $a & ./full.sh ${k}b $b & ./full.sh ${k}c $c & wait) 2>&1 | grep -v 画面 | sort | uniq -c
node heads.mjs $T > $k.json; /usr/bin/python3 - $k "$a" "$b" "$c" <<'P'
import sys,json; from PIL import Image,ImageStat
k,*g=sys.argv[1:]; H=json.load(open(k+'.json')); L=lambda c:((c/255+.055)/1.055)**2.4
for s,q in zip('abc',g):
    for i,t in enumerate(q.split()):
        a=Image.open(f'../frames/full_{k}{s}_{i}.jpg').convert('RGB'); b=Image.open(f'../f30h/{round(float(t)*30)+1:04d}.jpg').convert('RGB'); o=[]
        for n,(x,y,m) in enumerate(H[t]):
            box=[int(x-4*m),int(y+1.5*m),int(x+4*m),int(y+5.5*m)]
            if box[0]<0 or box[2]>1914 or box[1]<0 or box[3]>1076 or m<1: o.append('   -   '); continue
            p=ImageStat.Stat(a.crop(box)).median; r=ImageStat.Stat(b.crop(box)).median; o.append(f'人{n+1} {p}→{r} ×'+','.join(f'{L(v)/max(L(u),1e-4):.2f}' for u,v in zip(p,r)))
        print(t,' | '.join(o))
P
rm -f $k.json ../frames/full_${k}*
