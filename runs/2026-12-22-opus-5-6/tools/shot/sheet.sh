#!/bin/zsh
# sheet.sh out.jpg 秒… : 左=描画 右=動画 の組を2列で並べる
out=$1; shift; n=sh$$; ./full.sh $n $@ > /private/tmp/claude-501/s/787324840394/scratchpad/shot/$n.log 2>&1; grep -v "画面" /private/tmp/claude-501/s/787324840394/scratchpad/shot/$n.log | tail -2; rm -f /private/tmp/claude-501/s/787324840394/scratchpad/shot/$n.log
/usr/bin/python3 - $out $n $@ <<'P'
import sys
from PIL import Image
out,n,*T=sys.argv[1:]; W,H=480,270; R=(len(T)+1)//2; s=Image.new('RGB',(W*4+8,R*(H+6)),'#fff')
for i,t in enumerate(T):
    a=Image.open(f'../frames/full_{n}_{i}.jpg').convert('RGB').resize((W,H),Image.LANCZOS); b=Image.open(f'../f30h/{round(float(t)*30)+1:04d}.jpg').convert('RGB').resize((W,H),Image.LANCZOS)
    x=(i%2)*(2*W+8); y=(i//2)*(H+6); s.paste(a,(x,y)); s.paste(b,(x+W,y))
s.save(out,quality=90)
P
rm -f ../frames/full_${n}_*.jpg
