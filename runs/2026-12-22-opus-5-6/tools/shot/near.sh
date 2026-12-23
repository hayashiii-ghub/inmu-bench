#!/bin/zsh
# 顔の寄り: near.sh out.jpg 人0-4 "[表情]" 向き(度,度,…) 上下のずれ 画角
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; d=nr_$$; i=$2; y=${5:--.05}; f=${6:-6}
export PRE="(()=>{const P=DANCE.pose;DANCE.pose=(b,i,l)=>{const p=P(13,i,l);p.qH=[0,0,0,1];return p};window.HCX=DANCE.pose(13,$i,true).HC;stage.crew.forEach((d,k)=>{const s=d.head.userData.set;d.head.userData.set=()=>s(...$3);});const S=stage.draw;stage.draw=(b,v,l)=>{const h=HCX,a=v[3]*Math.PI/180;S(13,[h[0]+Math.sin(a)*v[2],h[1]+v[1],h[2]+Math.cos(a)*v[2],v[3],v[4],v[5]],true)};return 1})()"
k=(); for a in ${(s:,:)4}; do k+=("b13@0,$y,1.2,$a,0,$f"); done
node shoot.mjs $d 960x960 $k
/usr/bin/python3 - $d $1 ${#k} <<'P'
import sys; from PIL import Image
d,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); sh=Image.new('RGB',(960*n,960)); [sh.paste(Image.open(f'{d}/{k:03d}.jpg').resize((960,960)),(k*960,0)) for k in range(n)]; sh.save(o,quality=92)
P
rm -rf $d
