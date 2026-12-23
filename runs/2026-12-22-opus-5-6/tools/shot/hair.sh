#!/bin/zsh
# 食堂の人1の髪を、body.js の1行だけ変えた写しで比べる: hair.sh out.jpg "置き換え後の行1" "行2" "行3"（左端は動画）
cd /private/tmp/claude-501/s/787324840394/scratchpad; out=$1; shift; i=0; for v in "$@"; do i=$((i+1)); rm -rf var$i; cp -R /Users/hayashi/work/sandbox/2026-12-22/rooftop-dance var$i; /usr/bin/python3 - var$i/body.js "$v" <<'P'
import sys,re
p,v=sys.argv[1:]; L=open(p).read().split('\n'); k=[j for j,l in enumerate(L) if l.startswith('const HAIR2')][0]+1; L[k]=v; open(p,'w').write('\n'.join(L))
P
node --check var$i/body.js || exit 1; done
cd shot; for j in $(seq $i); do (URL_=file:///private/tmp/claude-501/s/787324840394/scratchpad/var$j/index.html node shoot.mjs hv$j 1914x1076 31.3 33.3 33.9 | grep -v 画面) & done; wait
/usr/bin/python3 - $out $i <<'P'
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,n=sys.argv[1],int(sys.argv[2]); W=1900//(n+1); o=Image.new('RGB',(W*(n+1),W*3))
for r,(f,b,b2) in enumerate(((940,(380,430,560,610),(380,430,560,610)),(1000,(200,410,380,590),(200,410,380,590)),(1018,(120,420,300,600),(120,420,300,600)))):
    for c in range(n+1):
        im=Image.open(S+(f'f30h/{f:04d}.jpg' if c==0 else f'shot/hv{c}/{r:03d}.jpg')).convert('RGB').crop(b); o.paste(im.resize((W,W),Image.LANCZOS),(c*W,r*W))
o.save(out,quality=93)
P
rm -rf hv? ../var?
