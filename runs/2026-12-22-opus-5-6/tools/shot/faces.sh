#!/bin/zsh
# 指定したコマの顔（動画の目印の近くを同じ倍率で切り出し）を 上=描画 下=動画 で並べる: faces.sh out.jpg "コマ:x,y,半幅" ...
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; o=$1; shift; d=fs_$$; T=(); for a in "$@"; do n=${a%%:*}; T+=($(( (n-1)/30.0 ))); done
node shoot.mjs $d 1914x1076 $T || { rm -rf $d; exit 1; }
../pose/face2 $d 1 1 >/dev/null 2>&1
/usr/bin/python3 - $d $o "$@" <<'P'
import sys; from PIL import Image
d,o,*a=sys.argv[1:]; W=min(400,1920//len(a)); s=Image.new('RGB',(W*len(a),2*W))
for i,q in enumerate(a):
    n,r=q.split(':'); v=[int(k) for k in r.split(',')]; x,y,h=v[:3]; X,Y=v[3:5] if len(v)>3 else (x,y)
    s.paste(Image.open(f'{d}/{i:03d}.jpg').convert('RGB').crop((X-h,Y-h,X+h,Y+h)).resize((W,W),Image.LANCZOS),(i*W,0)); s.paste(Image.open(f'../f30h/{int(n):04d}.jpg').convert('RGB').crop((x-h,y-h,x+h,y+h)).resize((W,W),Image.LANCZOS),(i*W,W))
s.save(o,quality=92)
P
rm -rf $d
