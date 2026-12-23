#!/bin/zsh
# 描画と動画を同じ切り出しで横に並べる: pair.sh out.jpg x0,y0,x1,y1(1914x1076) 秒...
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; o=$1; box=$2; shift 2; d=p_$$; node shoot.mjs $d 1914x1076 "$@" || { rm -rf $d; exit 1; }
/usr/bin/python3 - $d $o $box "$@" <<'P'
import sys; from PIL import Image
d,o,box,*ts=sys.argv[1:]; b=tuple(map(int,box.split(','))); w=960; h=round(w*(b[3]-b[1])/(b[2]-b[0])); sh=Image.new('RGB',(2*w,h*len(ts)))
for i,t in enumerate(ts):
    for x,p in ((0,f'{d}/{i:03d}.jpg'),(w,f'../f30h/{round(float(t)*30)+1:04d}.jpg')): sh.paste(Image.open(p).convert('RGB').crop(b).resize((w,h),Image.LANCZOS),(x,i*h))
sh.save(o,quality=88)
P
rm -rf $d
