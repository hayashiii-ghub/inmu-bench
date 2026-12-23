#!/bin/zsh
# まっすぐ前を向いた顔を 正面・斜め・横から撮る: neutral.sh out.jpg 人番号0-4 "[表情8値]" [画角]
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; d=nt_$$; i=$2; f=${4:-17}
export PRE="(()=>{const P=DANCE.pose;DANCE.pose=(b,i,l)=>{const p=P(13,i,l);p.qH=[0,0,0,1];return p};window.HCX=DANCE.pose(13,$i,true).HC;stage.crew.forEach((d,k)=>{const s=d.head.userData.set;d.head.userData.set=()=>s(...${3:-[0,0,0,0,0,0,0,0]});});const S=stage.draw;stage.draw=(b,v,l)=>{const h=HCX,a=v[3]*Math.PI/180;S(13,[h[0]+Math.sin(a)*v[2],h[1]+v[1],h[2]+Math.cos(a)*v[2],v[3],v[4],v[5]],true)};return HCX.map(v=>v.toFixed(3)).join()})()"
node shoot.mjs $d 1000x1000 "b13@0,-.006,1.2,0,0,4.2" "b13@0,-.05,1.2,0,0,4.2" "b13@0,-.035,1.2,30,0,5"
/usr/bin/python3 - $d $1 <<'P'
import sys; from PIL import Image
d,o=sys.argv[1:]; sh=Image.new('RGB',(3000,1000)); [sh.paste(Image.open(f'{d}/{k:03d}.jpg'),(k*1000,0)) for k in range(3)]; sh.resize((1980,660),Image.LANCZOS).save(o,quality=90)
P
rm -rf $d
