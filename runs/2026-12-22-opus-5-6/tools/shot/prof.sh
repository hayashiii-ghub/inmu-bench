#!/bin/zsh
# 横顔のカットを 左=描画 右=動画 で並べる: prof.sh out.jpg 秒...
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; o=$1; shift; ./full.sh pr_$$ "$@" || exit 1; /usr/bin/python3 - $o pr_$$ "$@" <<'P'
import sys; from PIL import Image
o,tag,*ts=sys.argv[1:]; W=960; H=835; n=len(ts); s=Image.new('RGB',(W*2,H*n))
for i,t in enumerate(ts):
    for x,p in ((0,f'../frames/full_{tag}_{i}.jpg'),(W,f'../f30h/{round(float(t)*30)+1:04d}.jpg')): s.paste(Image.open(p).convert('RGB').crop((330,0,1440,965)).resize((W,H),Image.LANCZOS),(x,i*H))
s.save(o,quality=90)
P
rm -f ../frames/full_pr_$$_*.jpg
