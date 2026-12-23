#!/bin/zsh
# 食堂の4つの時刻を、左=描画 右=動画 の全体で並べる: hall4.sh out.jpg 秒...
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; o=$1; shift; ./full.sh h4_$$ "$@" || exit 1; /usr/bin/python3 - $o h4_$$ "$@" <<'P'
import sys; from PIL import Image
o,tag,*ts=sys.argv[1:]; s=Image.new('RGB',(1920,540*len(ts)))
for k,t in enumerate(ts):
    s.paste(Image.open(f'../frames/full_{tag}_{k}.jpg').convert('RGB').resize((960,540),Image.LANCZOS),(0,540*k)); s.paste(Image.open(f'../f30h/{round(float(t)*30)+1:04d}.jpg').convert('RGB').resize((960,540),Image.LANCZOS),(960,540*k))
s.save(o,quality=90)
P
rm -f ../frames/full_h4_$$_*.jpg
