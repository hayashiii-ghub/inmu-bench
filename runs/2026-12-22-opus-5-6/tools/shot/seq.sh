#!/bin/zsh
# 同じ切り抜きを 上=動画・下=描画 で時刻順に並べ、100画素ごとの目盛りを付ける: seq.sh out.jpg x0,y0,x1,y1 コマ番号…
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; out=$1; box=$2; shift 2; ts=(); for n in $@; do ts+=($(python3 -c "print(round(($n-1)/30,4))")); done; id=sq$$
for g in 1 2 3; do sub=(); for ((i=g;i<=$#ts;i+=3)); do sub+=($ts[i]); done; (( $#sub )) && (node shoot.mjs $id$g 1914x1076 $sub | grep -v 画面) & done; wait
/usr/bin/python3 - $out $id $box "$@" <<'P'
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,id,box,*ns=sys.argv[1:]; b=tuple(map(int,box.split(','))); w=min(480,1920//len(ns)); k=w/(b[2]-b[0]); h=round((b[3]-b[1])*k); o=Image.new('RGB',(w*len(ns),h*2+4))
for i,n in enumerate(ns):
    for j,p in enumerate((f'f30h/{int(n):04d}.jpg',f'shot/{id}{i%3+1}/{i//3:03d}.jpg')):
        im=Image.open(S+p).convert('RGB').crop(b).resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(im)
        for x in range(-(-b[0]//100)*100,b[2],100): d.line([((x-b[0])*k,0),((x-b[0])*k,h)],fill=(255,255,0)); d.text(((x-b[0])*k+2,1),str(x),fill=(255,0,0))
        for y in range(-(-b[1]//100)*100,b[3],100): d.line([(0,(y-b[1])*k),(w,(y-b[1])*k)],fill=(255,255,0)); d.text((2,(y-b[1])*k+1),str(y),fill=(255,0,0))
        d.text((w-46,h-14),'n='+n,fill=(255,0,0)); o.paste(im,(i*w,j*(h+4)))
o.save(out,quality=93)
P
rm -rf $id?
