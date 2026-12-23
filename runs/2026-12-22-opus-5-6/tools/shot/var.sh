#!/bin/zsh
# 写しを変えて見比べる: var.sh out.jpg "コマ:x0,y0,x1,y1 コマ:…" 差分1.py 差分2.py …（左端は動画、"-" は今のまま）
cd /private/tmp/claude-501/s/787324840394/scratchpad; out=$1; box=$2; shift 2; i=0; ts=(); for q in ${(s: :)box}; do ts+=($(python3 -c "print(round((${q%%:*}-1)/30,4))")); done
for v in "$@"; do i=$((i+1)); rm -rf var$i; cp -R /Users/hayashi/work/sandbox/2026-12-22/rooftop-dance var$i; [[ $v == - ]] || ED_BASE=/private/tmp/claude-501/s/787324840394/scratchpad/var$i/ python3 $v || exit 1; for f in body hall face stage; do node --check var$i/$f.js || exit 1; done; done
cd shot; for j in $(seq $i); do (URL_=file:///private/tmp/claude-501/s/787324840394/scratchpad/var$j/index.html node shoot.mjs hv$j 1914x1076 $ts | grep -v 画面 | sed "s/^/$j: /") & done; wait
/usr/bin/python3 - $out $i "$box" <<'P'
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,n,box=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(); W=1900//(n+1); rows=[]
for r,q in enumerate(box):
    f,b=q.split(':'); b=tuple(map(int,b.split(','))); h=round(W*(b[3]-b[1])/(b[2]-b[0])); row=Image.new('RGB',(W*(n+1),h))
    for c in range(n+1): row.paste(Image.open(S+(f'f30h/{int(f):04d}.jpg' if c==0 else f'shot/hv{c}/{r:03d}.jpg')).convert('RGB').crop(b).resize((W,h),Image.LANCZOS),(c*W,0))
    rows.append(row)
o=Image.new('RGB',(W*(n+1),sum(r.height+4 for r in rows))); y=0
for r in rows: o.paste(r,(0,y)); y+=r.height+4
o.save(S+out,quality=93)
P
rm -rf hv? ../var?
