#!/bin/zsh
# 食堂の顔と首の画素が、頭の座標のどこかを取り出す: facemap.sh 出力.json コマ番号…（ver/）
S=/private/tmp/claude-501/s/787324840394/scratchpad; o=$1; shift; cd $S/shot; export URL_=file://$S/ver/index.html; L="[${(j:,:)@}]"
PRE="$(sed "s/__FRAMES__/$L/" facemap.js)" node shoot.mjs fm_$$ 1914x1076 > $o.txt; rm -rf fm_$$; python3 -I - $o <<'P'
import sys,json; t=open(sys.argv[1]+'.txt').read(); i=t.find('PRE '); s=t[i+4:].split('\n')[0]
if not s.startswith('{'): print(t[:1500]); sys.exit(1)
d=json.loads(s); json.dump(d,open(sys.argv[1],'w'))
from collections import Counter
for n,L in d.items(): print(n,dict(sorted(Counter(p[2] for p in L).items())))
print(t[i+4+len(s):][:600].strip())
P
rm -f $o.txt
