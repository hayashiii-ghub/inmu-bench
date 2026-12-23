#!/bin/zsh
# 動画（上）と描画（下）を並べる: cmp.sh out.jpg 列数 幅 秒...
out=$1; cols=$2; cw=$3; shift 3; cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; rm -rf c_$$; node shoot.mjs c_$$ 1280x720 "$@"
/usr/bin/python3 - $out $cols $cw c_$$ "$@" <<'P'
import sys; from PIL import Image,ImageDraw,ImageFont
out,cols,cw,d,*ts=sys.argv[1:]; cols=int(cols); cw=int(cw); ch=cw*9//16; F=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',max(11,cw//30)); rows=-(-len(ts)//cols)
sh=Image.new('RGB',(cols*cw,rows*(2*ch+4)))
for i,t in enumerate(ts):
    t=float(t); x=(i%cols)*cw; y=(i//cols)*(2*ch+4)
    a=Image.open(f'../f30/{round(t*30)+1:04d}.jpg').convert('RGB').resize((cw,ch),Image.LANCZOS); b=Image.open(f'{d}/{i:03d}.jpg').convert('RGB').resize((cw,ch),Image.LANCZOS)
    g=ImageDraw.Draw(a); s=f'{t:.2f} b{(t-4.189)*133/60:.2f}'; g.rectangle([0,0,len(s)*cw//49+4,cw//24],fill='black'); g.text((2,0),s,fill='yellow',font=F); sh.paste(a,(x,y)); sh.paste(b,(x,y+ch))
sh.save(out,quality=88)
P
rm -rf c_$$
