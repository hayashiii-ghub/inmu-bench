#!/bin/zsh
# 切り抜きを左=描画・右=動画で縦に並べる: zoom.sh out.jpg "秒:x0,y0,x1,y1" …（1914x1076の座標。3本同時に撮る）
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; out=$1; shift; typeset -U ts; ts=(${@%%:*}); n=$#ts; k=0; id=zm$$
for g in 1 2 3; do sub=(); for ((i=g;i<=n;i+=3)); do sub+=($ts[i]); done; (( $#sub )) && (node shoot.mjs $id$g 1914x1076 $sub | grep -v 画面; i=0; for t in $sub; do mv $id$g/$(printf %03d $i).jpg $id-$t.jpg; i=$((i+1)); done; rm -rf $id$g) & done; wait
/usr/bin/python3 - $out $id "$@" <<'P'
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,id,*a=sys.argv[1:]; row=[]
for s in a:
    t,b=s.split(':'); b=tuple(map(int,b.split(','))); h=round(960*(b[3]-b[1])/(b[2]-b[0])); r=Image.new('RGB',(1924,h))
    for j,im in enumerate([Image.open(S+f'shot/{id}-{t}.jpg'),Image.open(S+f'f30h/{round(float(t)*30)+1:04d}.jpg')]): r.paste(im.convert('RGB').crop(b).resize((960,h),Image.LANCZOS),(j*964,0))
    row.append(r)
o=Image.new('RGB',(1924,sum(r.height+4 for r in row))); y=0
for r in row: o.paste(r,(0,y)); y+=r.height+4
o.save(out,quality=93)
P
rm -f $id-*.jpg
